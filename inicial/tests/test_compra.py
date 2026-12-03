"""Cobertura funcional de la compra de extremo a extremo."""

from playwright.sync_api import Page, expect

from datos import COMPRADOR, ESTANDAR
from flows.compra_flow import CompraFlow
from pages.checkout_resumen_page import CheckoutResumenPage


def test_compra_completa_con_total_y_confirmacion(page: Page) -> None:
    def validar_resumen(resumen: CheckoutResumenPage) -> None:
        expect(resumen.total).to_have_text("Total: $49.66")

    confirmacion = CompraFlow(page).comprar(
        usuario=ESTANDAR,
        productos=("Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt"),
        comprador=COMPRADOR,
        validar_resumen=validar_resumen,
    )

    expect(confirmacion.mensaje_confirmacion).to_have_text("Thank you for your order!")
