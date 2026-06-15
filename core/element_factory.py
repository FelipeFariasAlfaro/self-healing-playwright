from core.self_healing import self_healing_engine


class ElementFactory:
    """
    Factory para la búsqueda de elementos web con Playwright.
    Integra el self-healing de forma transparente.
    """

    def __init__(self, page, timeout=10000, page_object_file=None):
        """
        Args:
            page: instancia de Playwright Page
            timeout: tiempo máximo de espera en milisegundos
            page_object_file: ruta al archivo del Page Object (para reemplazo de selectores)
        """
        self.page = page
        self.timeout = timeout
        self._page_object_file = page_object_file

    async def find(self, selector, action_description="Buscar elemento"):
        """
        Encuentra un elemento con self-healing integrado.

        Args:
            selector: selector CSS/Playwright
            action_description: descripción de la acción para contexto de IA

        Returns:
            Locator object encontrado
        """
        try:
            locator = self.page.locator(selector)
            await locator.wait_for(timeout=self.timeout, state="visible")
            return locator

        except Exception as e:
            if self_healing_engine.is_enabled:
                new_selector = await self_healing_engine.heal(
                    page=self.page,
                    locator_selector=selector,
                    action_description=action_description,
                    page_object_file=self._page_object_file,
                )

                if new_selector:
                    try:
                        locator = self.page.locator(new_selector)
                        await locator.wait_for(timeout=self.timeout, state="visible")
                        return locator
                    except Exception:
                        raise e

            raise e

    async def click(self, selector, action_description="Hacer click en elemento"):
        """Encuentra y hace click en un elemento."""
        locator = await self.find(selector, action_description)
        await locator.click()

    async def type_text(self, selector, text, action_description="Escribir texto"):
        """Encuentra un elemento, lo limpia y escribe texto."""
        locator = await self.find(selector, action_description)
        await locator.fill(text)

    async def get_text(self, selector, action_description="Obtener texto"):
        """Obtiene el texto de un elemento."""
        locator = await self.find(selector, action_description)
        return await locator.text_content()

    async def is_visible(self, selector, action_description="Verificar visibilidad"):
        """Verifica si un elemento es visible."""
        try:
            locator = self.page.locator(selector)
            await locator.wait_for(timeout=self.timeout, state="visible")
            return True
        except Exception:
            return False
