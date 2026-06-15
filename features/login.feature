Feature: Login y compra en SauceDemo
  Como usuario de SauceDemo
  Quiero poder iniciar sesión y agregar productos al carrito
  Para verificar el flujo básico de compra

  Background:
    Given el usuario está en la página de login

  @centyc1
  Scenario: Login exitoso y agregar producto al carrito
    When el usuario ingresa credenciales válidas
    And el usuario hace click en el botón de login
    Then el usuario debería ver la página de productos

  @centyc2
  Scenario: Login con credenciales inválidas
    When el usuario ingresa credenciales inválidas
    And el usuario hace click en el botón de login
    Then el usuario debería ver un mensaje de error
