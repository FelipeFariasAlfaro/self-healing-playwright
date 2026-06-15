from playwright.async_api import async_playwright, Browser, BrowserContext
from config.settings import settings


class BrowserFactory:
    """Factory para crear instancias del navegador Playwright."""
    
    _playwright = None  # Guardar referencia global

    @classmethod
    async def create_browser(cls) -> Browser:
        """Crea una instancia del navegador."""
        browser_name = settings.BROWSER.lower()
        
        # Inicializar playwright una sola vez
        if cls._playwright is None:
            cls._playwright = await async_playwright().start()
        
        try:
            if browser_name == "chromium":
                browser = await cls._playwright.chromium.launch(
                    headless=settings.HEADLESS,
                    args=["--no-sandbox", "--disable-dev-shm-usage", "--log-level=3"]
                )
            elif browser_name == "firefox":
                browser = await cls._playwright.firefox.launch(
                    headless=settings.HEADLESS
                )
            elif browser_name == "webkit":
                browser = await cls._playwright.webkit.launch(
                    headless=settings.HEADLESS
                )
            else:
                raise ValueError(f"Navegador '{browser_name}' no soportado. Use 'chromium', 'firefox' o 'webkit'.")
            
            return browser
        except Exception as e:
            print(f"Error al crear navegador: {e}")
            raise

    @staticmethod
    async def create_context(browser: Browser) -> BrowserContext:
        """Crea un contexto del navegador."""
        return await browser.new_context()

    @staticmethod
    async def create_page(context: BrowserContext):
        """Crea una página en el contexto."""
        page = await context.new_page()
        await page.set_viewport_size({"width": 1920, "height": 1080})
        return page
    
    @classmethod
    async def stop(cls):
        """Detiene la instancia de Playwright."""
        if cls._playwright:
            await cls._playwright.stop()
            cls._playwright = None
