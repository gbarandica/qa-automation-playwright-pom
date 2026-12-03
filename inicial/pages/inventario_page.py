"""Catálogo de productos de SauceDemo."""

from decimal import Decimal
from typing import Literal

from playwright.sync_api import Page

from pages.carrito_page import CarritoPage
from pages.components.encabezado import Encabezado


CriterioOrden = Literal["az", "za", "lohi", "hilo"]


class InventarioPage:
    """Permite consultar el catálogo, ordenarlo y agregar productos."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.encabezado = Encabezado(page)
        self.catalogo = page.get_by_test_id("inventory-list")
        self._productos = self.catalogo.get_by_test_id("inventory-item")
        self._nombre_producto = page.get_by_test_id("inventory-item-name")
        self._nombres = self._productos.locator(self._nombre_producto)
        self._precios = self._productos.get_by_test_id("inventory-item-price")
        self._selector_orden = page.get_by_test_id("product-sort-container")

    def agregar_al_carrito(self, nombre_producto: str) -> None:
        """Agrega el producto identificado por su nombre exacto."""
        producto = self._productos.filter(
            has=self._nombre_producto.and_(
                self.page.get_by_text(nombre_producto, exact=True)
            )
        )
        producto.get_by_role("button", name="Add to cart", exact=True).click()

    def ordenar_por(self, criterio: CriterioOrden) -> None:
        """Ordena por nombre (az, za) o por precio (lohi, hilo)."""
        self._selector_orden.select_option(value=criterio)

    def nombres_productos(self) -> list[str]:
        """Devuelve los nombres en el orden mostrado por el catálogo."""
        self.catalogo.wait_for()
        return self._nombres.all_inner_texts()

    def precios_productos(self) -> list[Decimal]:
        """Devuelve los importes en orden de catálogo y sin símbolo monetario."""
        self.catalogo.wait_for()
        return [
            Decimal(precio.strip().removeprefix("$"))
            for precio in self._precios.all_inner_texts()
        ]

    def abrir_carrito(self) -> CarritoPage:
        """Abre el carrito mediante el encabezado compartido."""
        self.encabezado.abrir_carrito()
        return CarritoPage(self.page)
