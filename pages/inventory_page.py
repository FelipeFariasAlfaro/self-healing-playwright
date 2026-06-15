from core.element_factory import ElementFactory


class InventoryPage:
    """Page Object para la página de Inventario (productos) de SauceDemo."""

    # Localizadores (selectores CSS para Playwright)
    TITLE = ".title"
    INVENTORY_LIST = ".inventory_list"
    FIRST_ITEM_NAME = ".inventory_item_name"
    FIRST_ADD_TO_CART_BTN = "[data-test='add-to-cart-sauce-labs-backpack']"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"

    def __init__(self, page):
        self.page = page
        self.elements = ElementFactory(page, page_object_file=__file__)

    async def is_page_loaded(self):
        """Verifica si la página de inventario está cargada."""
        return await self.elements.is_visible(
            self.TITLE,
            action_description="Verificar que el título de la página de productos es visible"
        )

    async def get_page_title(self):
        """Obtiene el título de la página."""
        return await self.elements.get_text(
            self.TITLE,
            action_description="Obtener el título de la página de inventario"
        )

    async def add_first_item_to_cart(self):
        """Agrega el primer producto al carrito."""
        await self.elements.click(
            self.FIRST_ADD_TO_CART_BTN,
            action_description="Hacer click en el botón 'Add to cart' del primer producto (Sauce Labs Backpack)"
        )

    async def get_cart_count(self):
        """Obtiene el número de items en el carrito."""
        return await self.elements.get_text(
            self.CART_BADGE,
            action_description="Obtener el número que muestra el badge del carrito de compras"
        )

    async def go_to_cart(self):
        """Navega al carrito de compras."""
        await self.elements.click(
            self.CART_LINK,
            action_description="Hacer click en el ícono del carrito de compras para ir al carrito"
        )
