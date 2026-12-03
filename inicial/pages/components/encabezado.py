"""Encabezado compartido de SauceDemo."""

from playwright.sync_api import Page


class Encabezado:
    """Expone el título y el contador, y permite abrir el carrito."""

    def __init__(self, page: Page) -> None:
        encabezado = page.get_by_test_id("header-container")
        self.titulo = encabezado.get_by_test_id("title")
        self.contador_carrito = encabezado.get_by_test_id("shopping-cart-badge")
        self._enlace_carrito = encabezado.get_by_test_id("shopping-cart-link")

    def abrir_carrito(self) -> None:
        """Pulsa el enlace al carrito."""
        self._enlace_carrito.click()
