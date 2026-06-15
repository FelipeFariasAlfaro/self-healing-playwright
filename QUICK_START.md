# 🚀 Quick Start - Self Healing con IA en Playwright

Guía rápida para empezar a usar el proyecto.

## Paso 1: Setup Inicial (5 minutos)

```bash
# 1. Crear entorno virtual
python -m venv .venv

# 2. Activar entorno
.venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Instalar navegadores
playwright install
```

## Paso 2: Configurar API Key (2 minutos)

```bash
# 1. Copiar archivo de ejemplo
copy .env.example .env

# 2. Editar .env y agregar tu API key
# Abre .env y reemplaza con tu API key en una de estas opciones:
# - GEMINI_API_KEY (recomendado)
# - OPENAI_API_KEY
# - CLAUDE_API_KEY
```

### Obtener tu API Key (elige una):

**Gemini (Google) - Recomendado:**
1. Ir a https://aistudio.google.com/apikey
2. Hacer click en "Create API key"
3. Copiar la key en el `.env`

**OpenAI:**
1. Ir a https://platform.openai.com/api-keys
2. Crear nueva key
3. Copiar en el `.env`

**Claude (Anthropic):**
1. Ir a https://console.anthropic.com/
2. Obtener API key
3. Copiar en el `.env`

## Paso 3: Ejecutar Pruebas (1 minuto)

```bash
# Ejecutar todas las pruebas
behave

# Ejecutar con salida detallada
behave --no-capture

# Ejecutar un escenario específico
behave --name "Login exitoso"
```

## Paso 4: Ver el Self Healing en Acción

Para ver el self-healing funcionando:

1. Edita el selector en cualquier Page Object (ej: `login_page.py`)
2. Cambia el selector a algo que no exista (ej: `#wrong-selector`)
3. Ejecuta las pruebas nuevamente
4. Verás cómo la IA automáticamente lo corrige

### Ejemplo:

```python
# En login_page.py - Cambiar esto:
INPUT_USERNAME = "#user-name"

# A esto:
INPUT_USERNAME = "#wrong-selector"  # ← Selector incorrecto

# Ejecutar pruebas:
# behave

# Resultado:
# 🔧 SELF HEALING ACTIVADO
# ✅ SELF HEALING EXITOSO
# Selector original: '#wrong-selector'
# Selector nuevo:    '#user-name'
```

## Archivos Importantes

- **`.env`** - Tu configuración (API keys, navegador, etc.)
- **`features/login.feature`** - Escenarios BDD
- **`pages/`** - Page Objects
- **`config/settings.py`** - Configuración centralizada
- **`core/self_healing.py`** - El motor de IA

## Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'playwright'"
```bash
pip install -r requirements.txt
playwright install
```

### ❌ "The Playwright browsers are not installed"
```bash
playwright install
```

### ❌ "No API key configured"
1. Abre `.env`
2. Asegúrate de que tu API key esté en la variable correcta
3. Reinicia la terminal

### ❌ Self Healing no se activa
- Verifica `SELF_HEALING_ENABLED=true` en `.env`
- Revisa que tu API key sea válida
- Asegúrate de tener conexión a internet

## Cambiar Navegador

En `.env`, cambia `BROWSER`:
```
BROWSER=chromium     # Chromium (default)
BROWSER=firefox      # Firefox
BROWSER=webkit       # Safari (WebKit)
```

## Cambiar Proveedor de IA

En `.env`, cambia `AI_PROVIDER`:
```
AI_PROVIDER=gemini   # Google Gemini (default)
AI_PROVIDER=openai   # OpenAI GPT
AI_PROVIDER=claude   # Anthropic Claude
```

## Ejecutar en Headless (sin interfaz gráfica)

En `.env`:
```
HEADLESS=true
```

## Próximos Pasos

1. Explora los Page Objects en `pages/`
2. Agrégale nuevos selectores
3. Juega con cambiar selectores y verlo autorrepararse
4. Crea nuevas features en `features/`

## Documentación Completa

Para más detalles, lee [README.md](README.md)

---

**¿Necesitas ayuda?** Revisa los comentarios en el código o contacta al equipo de Centyc.

**¡Happy Testing! 🚀**
