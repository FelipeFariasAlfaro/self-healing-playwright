from behave import given, when, then
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@given("el usuario está en la página de login")
def step_user_on_login_page(context):
    context.login_page = LoginPage(context.page)
    context.loop.run_until_complete(context.login_page.navigate())


@when("el usuario ingresa credenciales válidas")
def step_user_enters_valid_credentials(context):
    context.loop.run_until_complete(context.login_page.enter_username("standard_user"))
    context.loop.run_until_complete(context.login_page.enter_password("secret_sauce"))


@when("el usuario ingresa credenciales inválidas")
def step_user_enters_invalid_credentials(context):
    context.loop.run_until_complete(context.login_page.enter_username("invalid_user"))
    context.loop.run_until_complete(context.login_page.enter_password("wrong_password"))


@when("el usuario hace click en el botón de login")
def step_user_clicks_login(context):
    context.loop.run_until_complete(context.login_page.click_login())


@then("el usuario debería ver la página de productos")
def step_user_sees_products_page(context):
    context.inventory_page = InventoryPage(context.page)
    is_loaded = context.loop.run_until_complete(context.inventory_page.is_page_loaded())
    assert is_loaded, "La página de productos no se cargó correctamente"


@when("el usuario agrega el primer producto al carrito")
def step_user_adds_first_product(context):
    context.loop.run_until_complete(context.inventory_page.add_first_item_to_cart())


@then("el carrito debería mostrar {count:d} item")
def step_cart_shows_count(context, count):
    cart_count = context.loop.run_until_complete(context.inventory_page.get_cart_count())
    assert cart_count == str(count), f"Se esperaba {count} item(s) pero se encontró {cart_count}"


@when("el usuario navega al carrito")
def step_user_goes_to_cart(context):
    context.loop.run_until_complete(context.inventory_page.go_to_cart())


@then('el usuario debería ver el producto "{product_name}" en el carrito')
def step_user_sees_product_in_cart(context, product_name):
    context.cart_page = CartPage(context.page)
    is_item = context.loop.run_until_complete(context.cart_page.is_item_in_cart())
    assert is_item, "No hay items en el carrito"
    item_name = context.loop.run_until_complete(context.cart_page.get_item_name())
    assert item_name == product_name, f"Se esperaba '{product_name}' pero se encontró '{item_name}'"


@then("el usuario debería ver un mensaje de error")
def step_user_sees_error_message(context):
    error = context.loop.run_until_complete(context.login_page.get_error_message())
    assert error, "No se mostró mensaje de error"
    assert "Username and password do not match" in error or "Epic sadface" in error
