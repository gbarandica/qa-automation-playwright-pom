"""Formulario de datos del comprador de SauceDemo."""

from playwright.sync_api import Page

from datos import Comprador
from pages.checkout_resumen_page import CheckoutResumenPage


class CheckoutDatosPage:
    """Completa los datos del comprador y avanza al resumen."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._campo_nombre = page.get_by_test_id("firstName")
        self._campo_apellido = page.get_by_test_id("lastName")
        self._campo_codigo_postal = page.get_by_test_id("postalCode")
        self._boton_continuar = page.get_by_test_id("continue")

    def llenar(self, comprador: Comprador) -> None:
        """Rellena los datos del comprador."""
        self._campo_nombre.fill(comprador.nombre)
        self._campo_apellido.fill(comprador.apellido)
        self._campo_codigo_postal.fill(comprador.codigo_postal)

    def continuar(self) -> CheckoutResumenPage:
        """Envía el formulario y devuelve el resumen del pedido."""
        self._boton_continuar.click()
        return CheckoutResumenPage(self.page)
