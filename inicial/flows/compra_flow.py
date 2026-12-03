"""Flujo de compra de extremo a extremo en SauceDemo."""

from collections.abc import Callable, Sequence

from playwright.sync_api import Page

from datos import Comprador, Usuario
from pages.checkout_completo_page import CheckoutCompletoPage
from pages.checkout_resumen_page import CheckoutResumenPage
from pages.login_page import LoginPage


class CompraFlow:
    """Coordina la compra mediante los Page Objects."""

    def __init__(self, page: Page) -> None:
        """Conserva la página utilizada durante todo el recorrido."""
        self.page = page

    def comprar(
        self,
        usuario: Usuario,
        productos: Sequence[str],
        comprador: Comprador,
        validar_resumen: Callable[[CheckoutResumenPage], None] | None = None,
    ) -> CheckoutCompletoPage:
        """Completa la compra tras ejecutar la validación opcional del resumen."""
        login = LoginPage(self.page).abrir()
        inventario = login.iniciar_sesion(usuario.nombre, usuario.clave)
        for producto in productos:
            inventario.agregar_al_carrito(producto)

        carrito = inventario.abrir_carrito()
        datos_checkout = carrito.continuar_compra()
        datos_checkout.llenar(comprador)
        resumen = datos_checkout.continuar()

        if validar_resumen is not None:
            validar_resumen(resumen)

        return resumen.finalizar()
