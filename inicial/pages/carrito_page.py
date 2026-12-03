"""Carrito de compras de SauceDemo."""

from playwright.sync_api import Page

from pages.checkout_datos_page import CheckoutDatosPage


class CarritoPage:
    """Expone los productos del carrito y permite iniciar el checkout."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.lista_productos = page.get_by_test_id("cart-list")
        self._nombres = self.lista_productos.get_by_test_id("inventory-item-name")
        self._boton_checkout = page.get_by_test_id("checkout")

    def nombres_productos(self) -> list[str]:
        """Devuelve los nombres de los productos en el carrito."""
        self.lista_productos.wait_for()
        return self._nombres.all_inner_texts()

    def continuar_compra(self) -> CheckoutDatosPage:
        """Abre el formulario de datos del comprador."""
        self._boton_checkout.click()
        return CheckoutDatosPage(self.page)
