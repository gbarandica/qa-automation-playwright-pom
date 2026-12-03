"""Cobertura funcional del carrito de SauceDemo."""

from collections import Counter

from playwright.sync_api import Page, expect

from datos import ESTANDAR
from pages.login_page import LoginPage


def test_carrito_contiene_los_dos_productos_agregados(page: Page) -> None:
    mochila = "Sauce Labs Backpack"
    camiseta = "Sauce Labs Bolt T-Shirt"
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)

    inventario.agregar_al_carrito(mochila)
    expect(inventario.encabezado.contador_carrito).to_have_text("1")

    inventario.agregar_al_carrito(camiseta)
    expect(inventario.encabezado.contador_carrito).to_have_text("2")

    carrito = inventario.abrir_carrito()
    assert Counter(carrito.nombres_productos()) == Counter([mochila, camiseta])
