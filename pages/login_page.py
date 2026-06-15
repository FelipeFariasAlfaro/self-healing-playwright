from core.element_factory import ElementFactory
from config.settings import settings


class LoginPage:
    """Page Object para la página de Login de SauceDemo."""

    # Localizadores (selectores CSS para Playwright)
    INPUT_USERNAME = "#user-name"
    INPUT_PASSWORD = "#password"
    BTN_LOGIN = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    def __init__(self, page):
        self.page = page
        self.elements = ElementFactory(page, page_object_file=__file__)

    async def navigate(self):
        """Navega a la página de login."""
        await self.page.goto(settings.BASE_URL)

    async def enter_username(self, username):
        """Ingresa el nombre de usuario."""
        await self.elements.type_text(
            self.INPUT_USERNAME,
            username,
            action_description="Ingresar nombre de usuario en el campo username del login"
        )

    async def enter_password(self, password):
        """Ingresa la contraseña."""
        await self.elements.type_text(
            self.INPUT_PASSWORD,
            password,
            action_description="Ingresar contraseña en el campo password del login"
        )

    async def click_login(self):
        """Hace click en el botón de login."""
        await self.elements.click(
            self.BTN_LOGIN,
            action_description="Hacer click en el botón de Login para iniciar sesión"
        )

    async def login(self, username, password):
        """Realiza el flujo completo de login."""
        await self.enter_username(username)
        await self.enter_password(password)
        await self.click_login()

    async def get_error_message(self):
        """Obtiene el mensaje de error."""
        return await self.elements.get_text(
            self.ERROR_MESSAGE,
            action_description="Obtener el mensaje de error del formulario de login"
        )
