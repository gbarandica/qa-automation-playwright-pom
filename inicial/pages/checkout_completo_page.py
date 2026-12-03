"""Confirmación de compra de SauceDemo."""

from playwright.sync_api import Page


class CheckoutCompletoPage:
    """Expone el mensaje de confirmación del pedido."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.mensaje_confirmacion = page.get_by_test_id("complete-header")
