import os
import re
import asyncio
from concurrent.futures import ThreadPoolExecutor

from config.settings import settings


class AIProvider:
    """Clase base para proveedores de IA."""

    def generate(self, prompt):
        raise NotImplementedError


class GeminiProvider(AIProvider):
    """Proveedor de IA usando Google Gemini."""

    def __init__(self):
        from google import genai
        self._client = genai.Client(api_key=settings.GEMINI_API_KEY)

    def generate(self, prompt):
        response = self._client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )
        return response.text


class OpenAIProvider(AIProvider):
    """Proveedor de IA usando OpenAI (GPT)."""

    def __init__(self):
        from openai import OpenAI
        self._client = OpenAI(api_key=settings.OPENAI_API_KEY)

    def generate(self, prompt):
        response = self._client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "Eres un experto en automatización de pruebas con Playwright."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content


class ClaudeProvider(AIProvider):
    """Proveedor de IA usando Anthropic Claude."""

    def __init__(self):
        from anthropic import Anthropic
        self._client = Anthropic(api_key=settings.CLAUDE_API_KEY)

    def generate(self, prompt):
        response = self._client.messages.create(
            model=settings.CLAUDE_MODEL,
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt},
            ],
        )
        return response.content[0].text


def create_ai_provider():
    """Factory para crear el proveedor de IA según la configuración."""
    providers = {
        "gemini": GeminiProvider,
        "openai": OpenAIProvider,
        "claude": ClaudeProvider,
    }

    provider_name = settings.AI_PROVIDER
    if provider_name not in providers:
        raise ValueError(
            f"Proveedor de IA '{provider_name}' no soportado. "
            f"Opciones válidas: {', '.join(providers.keys())}"
        )

    return providers[provider_name]()


class SelfHealingEngine:
    """
    Motor de Self Healing con IA para Playwright.
    Soporta Gemini, OpenAI y Claude como proveedores de IA.
    Cuando un localizador falla, envía el HTML de la página junto con el contexto
    del paso actual a la IA para obtener un nuevo localizador válido.
    """

    def __init__(self):
        self._enabled = settings.SELF_HEALING_ENABLED
        self._replace_locator = settings.SELF_HEALING_REPLACE_LOCATOR
        self._provider = None
        self._healing_log = []
        self._current_step = ""
        # ThreadPoolExecutor para llamadas bloqueantes a IA
        self._executor = ThreadPoolExecutor(max_workers=1)

        if self._enabled:
            try:
                self._provider = create_ai_provider()
            except Exception as e:
                print(f"⚠️  Error al inicializar proveedor de IA ({settings.AI_PROVIDER}): {e}")
                self._enabled = False

    @property
    def is_enabled(self):
        return self._enabled

    @property
    def healing_log(self):
        return self._healing_log

    def set_current_step(self, step_text):
        """Registra el step de Behave que se está ejecutando actualmente."""
        self._current_step = step_text

    async def heal(self, page, locator_selector, action_description, page_object_file=None):
        """
        Intenta curar un localizador fallido usando IA.

        Args:
            page: instancia de Playwright Page
            locator_selector: selector que falló (string)
            action_description: descripción del paso/acción que se intentaba realizar
            page_object_file: ruta al archivo del Page Object (para reemplazo)

        Returns:
            str: nuevo selector o None si no pudo curar
        """
        if not self._enabled:
            return None

        print("\n" + "=" * 70)
        print(f"🔧 SELF HEALING ACTIVADO (Provider: {settings.AI_PROVIDER.upper()})")
        print(f"   Selector fallido: '{locator_selector}'")
        print(f"   Acción: {action_description}")
        print("=" * 70)

        # Obtener el HTML de la página
        page_html = await self._get_page_html(page)

        # Consultar a la IA de forma no bloqueante
        new_selector = await self._ask_ai(locator_selector, action_description, page_html)

        if new_selector:
            print(f"\n✅ SELF HEALING EXITOSO")
            print(f"   Selector original: '{locator_selector}'")
            print(f"   Selector nuevo:    '{new_selector}'")
            print("=" * 70 + "\n")

            # Registrar en el log
            self._healing_log.append({
                "original": locator_selector,
                "healed": new_selector,
                "action": action_description,
                "provider": settings.AI_PROVIDER,
            })

            # Reemplazar en archivo si está configurado
            if self._replace_locator and page_object_file:
                self._replace_in_file(page_object_file, locator_selector, new_selector)

            return new_selector
        else:
            print(f"\n❌ SELF HEALING FALLÓ - No se pudo determinar un nuevo selector")
            print("=" * 70 + "\n")
            return None

    async def _get_page_html(self, page):
        """Obtiene el HTML de la página actual, limitado para no exceder tokens."""
        html = await page.content()
        # Limitar a 15000 caracteres para no exceder límites de la API
        if len(html) > 15000:
            html = html[:15000] + "\n<!-- HTML truncado -->"
        return html

    async def _ask_ai(self, locator_selector, action_description, page_html):
        """
        Consulta a la IA para obtener un nuevo selector (NO BLOQUEANTE).

        Returns:
            str: nuevo selector o None
        """
        prompt = f"""Eres un experto en automatización de pruebas con Playwright.
Un selector ha fallido y necesito que analices el HTML para encontrar el elemento correcto.

CONTEXTO:
- Step de Behave en ejecución: {self._current_step}
- Acción que se intentaba realizar: {action_description}
- Selector que falló: {locator_selector}

HTML DE LA PÁGINA:
```html
{page_html}
```

INSTRUCCIONES:
1. Analiza el HTML y encuentra el elemento que corresponde a la acción descrita.
2. Proporciona un nuevo selector que funcione con Playwright.
3. Prioriza selectores estables: id > data-test > css selector > xpath.
4. El selector debe ser lo más específico y resistente a cambios posible.
5. Usa selectores de Playwright (no XPath si es posible).

RESPONDE ÚNICAMENTE en este formato exacto (sin explicaciones adicionales):
SELECTOR: <nuevo_selector>

Donde nuevo_selector es el selector CSS/Playwright que funcionará.
"""

        try:
            # Ejecutar llamada bloqueante en thread pool para no bloquear el event loop
            loop = asyncio.get_event_loop()
            response_text = await loop.run_in_executor(
                self._executor,
                self._provider.generate,
                prompt
            )
            return self._parse_response(response_text)
        except Exception as e:
            print(f"   ⚠️  Error al consultar {settings.AI_PROVIDER}: {e}")
            return None

    def _parse_response(self, response_text):
        """Parsea la respuesta de la IA para extraer el selector."""
        try:
            selector_match = re.search(r"SELECTOR:\s*(.+)", response_text)

            if selector_match:
                selector = selector_match.group(1).strip()
                return selector

        except Exception as e:
            print(f"   ⚠️  Error al parsear respuesta de IA: {e}")

        return None

    def _replace_in_file(self, file_path, old_selector, new_selector):
        """
        Reemplaza el selector en el archivo del Page Object.
        Busca el patrón del selector con regex flexible.
        """
        try:
            if not os.path.exists(file_path):
                print(f"   ⚠️  Archivo no encontrado para reemplazo: {file_path}")
                return

            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            # Escapar caracteres especiales de regex
            escaped_old = re.escape(old_selector)

            # Patrón flexible que busca el selector con variaciones de espacios y comillas
            pattern = (
                r"""(?:["']"""
                + escaped_old
                + r"""["'])"""
            )

            match = re.search(pattern, content)

            if match:
                # Detectar qué tipo de comilla se usa en el archivo
                quote_char = match.group(0)[0]

                # Construir el reemplazo
                replacement = f'{quote_char}{new_selector}{quote_char}'

                # Reemplazar solo la primera ocurrencia
                new_content = content[:match.start()] + replacement + content[match.end():]

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)

                print(f"\n📝 SELECTOR REEMPLAZADO EN ARCHIVO:")
                print(f"   Archivo: {file_path}")
                print(f"   Original: '{old_selector}'")
                print(f"   Nuevo:    '{new_selector}'")
            else:
                print(f"   ⚠️  No se encontró el selector '{old_selector}' en {file_path}")

        except Exception as e:
            print(f"   ⚠️  Error al reemplazar en archivo: {e}")

    def print_summary(self):
        """Imprime un resumen de todas las curaciones realizadas."""
        if not self._healing_log:
            return

        print("\n" + "=" * 70)
        print("📊 RESUMEN DE SELF HEALING")
        print("=" * 70)
        print(f"   Total de curaciones: {len(self._healing_log)}")
        print(f"   Proveedor de IA: {settings.AI_PROVIDER.upper()}")
        print("-" * 70)

        for i, entry in enumerate(self._healing_log, 1):
            print(f"\n   [{i}] Acción: {entry['action']}")
            print(f"       Original: {entry['original']}")
            print(f"       Curado:   {entry['healed']}")
            print(f"       Provider: {entry['provider']}")

        print("\n" + "=" * 70)

    def __del__(self):
        """Limpiar recursos."""
        if hasattr(self, "_executor"):
            self._executor.shutdown(wait=False)


# Instancia global
self_healing_engine = SelfHealingEngine()
