# 🔧 Self Healing con IA en Playwright + Behave

Proyecto de automatización de pruebas con **Playwright + Behave** que implementa un sistema de **Self Healing con IA (Gemini, OpenAI, Claude)** para recuperarse automáticamente de selectores rotos.

Esta es una **réplica mejorada del proyecto Selenium** adaptada para usar Playwright, con todo el poder del self-healing integrado.

## 📁 Estructura del Proyecto

```
├── config/
│   ├── settings.py          # Configuración centralizada desde .env
│   └── __init__.py
├── core/
│   ├── browser_factory.py   # Factory para crear instancias del navegador
│   ├── element_factory.py   # Factory para buscar elementos con self-healing
│   ├── self_healing.py      # 🧠 Motor de Self Healing con IA
│   └── __init__.py
├── pages/
│   ├── login_page.py        # Page Object - Login
│   ├── inventory_page.py    # Page Object - Inventario
│   ├── cart_page.py         # Page Object - Carrito
│   └── __init__.py
├── features/
│   ├── login.feature        # Escenarios BDD
│   ├── environment.py       # Hooks de Behave
│   └── steps/
│       ├── login_steps.py   # Implementación de pasos
│       └── __init__.py
├── .env                     # Variables de entorno (no commitear)
├── .env.example             # Ejemplo de configuración
├── requirements.txt         # Dependencias
└── README.md
```

## 🚀 Instalación

### 1. Crear entorno virtual:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac
```

### 2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

### 3. Instalar navegadores de Playwright:
```bash
playwright install
```

### 4. Configurar variables de entorno:
```bash
# Copiar el ejemplo y editar con tu API key
copy .env.example .env
```

### 5. Obtener API Key (elige una opción):

**Gemini (Recomendado):**
- Ir a [Google AI Studio](https://aistudio.google.com/apikey)
- Crear una API Key
- Pegarla en el archivo `.env` bajo `GEMINI_API_KEY`

**OpenAI:**
- Ir a [OpenAI Platform](https://platform.openai.com/api-keys)
- Crear una API Key
- Pegarla en el archivo `.env` bajo `OPENAI_API_KEY`

**Claude (Anthropic):**
- Ir a [Anthropic Console](https://console.anthropic.com/)
- Crear una API Key
- Pegarla en el archivo `.env` bajo `CLAUDE_API_KEY`

## ⚙️ Configuración (.env)

| Variable | Descripción | Valores |
|----------|-------------|---------|
| `AI_PROVIDER` | Proveedor de IA a usar | `gemini` / `openai` / `claude` |
| `GEMINI_API_KEY` | API Key de Google Gemini | Tu key |
| `GEMINI_MODEL` | Modelo de Gemini | `gemini-2.0-flash` |
| `OPENAI_API_KEY` | API Key de OpenAI | Tu key |
| `OPENAI_MODEL` | Modelo de OpenAI | `gpt-4o-mini` |
| `CLAUDE_API_KEY` | API Key de Anthropic | Tu key |
| `CLAUDE_MODEL` | Modelo de Claude | `claude-sonnet-4-20250514` |
| `SELF_HEALING_ENABLED` | Activar/desactivar self healing | `true` / `false` |
| `SELF_HEALING_REPLACE_LOCATOR` | Reemplazar selector en archivo | `true` / `false` |
| `BROWSER` | Navegador a usar | `chromium` / `firefox` / `webkit` |
| `HEADLESS` | Ejecutar sin interfaz gráfica | `true` / `false` |
| `BASE_URL` | URL base de la aplicación | URL |

## 🧪 Ejecutar Pruebas

```bash
# Ejecutar todas las pruebas
behave

# Ejecutar con más detalle
behave --no-capture

# Ejecutar un escenario específico
behave --name "Login exitoso"

# Ejecutar con tag específico
behave --tags=@centyc1
```

## 🧠 ¿Cómo funciona el Self Healing?

1. **Detección de fallo:** Cuando un selector no encuentra el elemento, se activa el self-healing.
2. **Captura de contexto:** Se obtiene el HTML de la página actual.
3. **Consulta a IA:** Se envía a la IA el HTML, el selector fallido y la descripción de la acción.
4. **Nuevo selector:** La IA analiza el HTML y devuelve un selector alternativo.
5. **Reintento:** Se intenta encontrar el elemento con el nuevo selector.
6. **Reemplazo (opcional):** Si `SELF_HEALING_REPLACE_LOCATOR=true`, el selector se actualiza en el archivo del Page Object.

### Salida en consola cuando se activa:

```
======================================================================
🔧 SELF HEALING ACTIVADO (Provider: GEMINI)
   Selector fallido: '#user-name-old'
   Acción: Ingresar nombre de usuario en el campo username del login
======================================================================

✅ SELF HEALING EXITOSO
   Selector original: '#user-name-old'
   Selector nuevo:    '#user-name'
======================================================================
```

## 🧩 Patrón Page Object Model (POM)

Cada página tiene su propio Page Object que utiliza `ElementFactory`. El element factory integra el self-healing de forma transparente.

### Ejemplo:

```python
from core.element_factory import ElementFactory

class MiPage:
    # Definir selectores CSS
    MI_BOTON = "#mi-boton"
    
    def __init__(self, page):
        self.page = page
        self.elements = ElementFactory(page, page_object_file=__file__)
    
    async def click_mi_boton(self):
        await self.elements.click(
            self.MI_BOTON,
            action_description="Click en mi botón para hacer algo"
        )
```

## 📝 Diferencias principales vs. Proyecto Selenium

| Aspecto | Selenium | Playwright |
|--------|----------|-----------|
| Framework | Selenium WebDriver | Playwright |
| Async | No nativo | Nativo (async/await) |
| Navegadores | Chrome, Firefox, Edge | Chromium, Firefox, WebKit |
| Localizadores | Múltiples By types | Selectores CSS principalmente |
| Instalación drivers | WebDriver Manager | Playwright instala automáticamente |
| Velocidad | Más lenta | Más rápida |

## 🎯 Ventajas de Playwright

- ✅ **Más rápido:** Ejecuta las pruebas significativamente más rápido
- ✅ **Soporte múltiples navegadores:** Chrome, Firefox, Safari (WebKit)
- ✅ **Mejor debugging:** Network inspector, time-travel debugging
- ✅ **Manejo automático de drivers:** No requiere descargar drivers
- ✅ **Async nativo:** Mejor rendimiento con operaciones asincrónicas

## 🔧 Troubleshooting

### Error: "No module named 'playwright'"
```bash
pip install playwright
playwright install
```

### Error: "No module named 'google.genai'"
```bash
pip install google-genai
```

### Los selectores no se actualizan
Asegúrate de que `SELF_HEALING_REPLACE_LOCATOR=true` en el `.env`

### Self Healing no se activa
Verifica que:
- `SELF_HEALING_ENABLED=true` en `.env`
- Tu API key del proveedor de IA está configurada correctamente
- Tienes conexión a internet

## 📊 Resumen de Curaciones

Al finalizar la suite de pruebas, se imprime un resumen como este:

```
======================================================================
📊 RESUMEN DE SELF HEALING
======================================================================
   Total de curaciones: 2
   Proveedor de IA: GEMINI
----------------------------------------------------------------------

   [1] Acción: Ingresar nombre de usuario en el campo username del login
       Original: #user-name-old
       Curado:   #user-name
       Provider: gemini

   [2] Acción: Hacer click en el botón de Login para iniciar sesión
       Original: #login-button-old
       Curado:   #login-button
       Provider: gemini

======================================================================
```

## 🚀 Próximas mejoras

- [ ] Integración con CI/CD (GitHub Actions, GitLab CI)
- [ ] Reporte HTML mejorado
- [ ] Captura de screenshots en fallos
- [ ] Integración con video recording
- [ ] Dashboard de self-healing

## 📝 Notas

- La web de pruebas usada es [SauceDemo](https://www.saucedemo.com), una app de demo para testing.
- Credenciales válidas: `standard_user` / `secret_sauce`
- El self-healing solo se activa cuando un selector falla, no afecta el rendimiento normal.
- Los selectores se escriben en formato CSS estándar (como en Playwright)

## 📧 Contacto

Proyecto creado por **Centyc** para demostraciones de testing con IA.

---

**¡Happy Testing! 🚀**
