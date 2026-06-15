import sys
import os
import asyncio

# Agregar el directorio raíz al path para imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.browser_factory import BrowserFactory
from core.self_healing import self_healing_engine


def before_all(context):
    """Se ejecuta antes de todas las pruebas."""
    print("\n Iniciando suite de pruebas con Playwright...")
    if self_healing_engine.is_enabled:
        print(" Self Healing con IA: ACTIVADO")
    else:
        print(" Self Healing con IA: DESACTIVADO")
    print()


async def _create_browser_and_page():
    """Crea el navegador y la página."""
    browser = await BrowserFactory.create_browser()
    context = await BrowserFactory.create_context(browser)
    page = await BrowserFactory.create_page(context)
    return browser, context, page


def before_scenario(context, scenario):
    """Se ejecuta antes de cada escenario."""
    # Crear nuevo event loop para cada escenario (Behave requiere esto)
    try:
        # Cerrar loop anterior si existe
        if hasattr(context, "loop") and context.loop and not context.loop.is_closed():
            context.loop.close()
    except:
        pass
    
    # Crear nuevo loop
    context.loop = asyncio.new_event_loop()
    asyncio.set_event_loop(context.loop)

    # Crear navegador y página
    context.browser, context.browser_context, context.page = context.loop.run_until_complete(
        _create_browser_and_page()
    )
    print(f"\n Ejecutando: {scenario.name}")


def before_step(context, step):
    """Se ejecuta antes de cada step. Registra el step actual para el self-healing."""
    self_healing_engine.set_current_step(f"{step.keyword} {step.name}")


def after_scenario(context, scenario):
    """Se ejecuta después de cada escenario."""
    async def _close_browser():
        if hasattr(context, "page") and context.page:
            await context.page.close()
        if hasattr(context, "browser_context") and context.browser_context:
            await context.browser_context.close()
        if hasattr(context, "browser") and context.browser:
            await context.browser.close()

    if hasattr(context, "loop") and context.loop:
        try:
            context.loop.run_until_complete(_close_browser())
        finally:
            context.loop.close()

    if scenario.status == "failed":
        print(f"  FALLÓ: {scenario.name}")
    else:
        print(f"  PASÓ: {scenario.name}")


def after_all(context):
    """Se ejecuta después de todas las pruebas."""
    # Detener Playwright
    async def _stop_playwright():
        await BrowserFactory.stop()
    
    # Usar el loop existente si está disponible
    if hasattr(context, "loop") and context.loop and not context.loop.is_closed():
        context.loop.run_until_complete(_stop_playwright())
    
    # Imprimir resumen de self-healing
    self_healing_engine.print_summary()
    print("\n🏁 Suite de pruebas finalizada.\n")
