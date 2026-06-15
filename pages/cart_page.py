from core.element_factory import ElementFactory


class CartPage:
    """Page Object para la página del Carrito de SauceDemo."""

    # Localizadores (selectores CSS para Playwright)
    TITLE = ".title"
    CART_ITEM = ".cart_item"
    ITEM_NAME = ".inventory_item_name"
    REMOVE_BTN = "[data-test='remove-sauce-labs-backpack']"
    CHECKOUT_BTN = "#checkout"

    def __init__(self, page):
        self.page = page
        self.elements = ElementFactory(page, page_object_file=__file__)

    async def is_page_loaded(self):
        """Verifica si la página del carrito está cargada."""
        return await self.elements.is_visible(
            self.TITLE,
            action_description="Verificar que el título de la página del carrito es visible"
        )

    async def get_item_name(self):
        """Obtiene el nombre del item en el carrito."""
        return await self.elements.get_text(
            self.ITEM_NAME,
            action_description="Obtener el nombre del producto en el carrito de compras"
        )

    async def is_item_in_cart(self):
        """Verifica si hay un item en el carrito."""
        return await self.elements.is_visible(
            self.CART_ITEM,
            action_description="Verificar que hay al menos un producto en el carrito"
        )
