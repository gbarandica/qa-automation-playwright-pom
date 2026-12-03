"""Resumen del pedido de SauceDemo."""

from playwright.sync_api import Page

from pages.checkout_completo_page import CheckoutCompletoPage


class CheckoutResumenPage:
    """Expone el total y permite finalizar la compra."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.total = page.get_by_test_id("total-label")
        self._boton_finalizar = page.get_by_test_id("finish")

    def finalizar(self) -> CheckoutCompletoPage:
        """Confirma el pedido y devuelve la pantalla de confirmación."""
        self._boton_finalizar.click()
        return CheckoutCompletoPage(self.page)
