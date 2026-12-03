"""Cobertura de los cuatro criterios de ordenamiento del catálogo."""

import pytest
from playwright.sync_api import Page

from datos import ESTANDAR
from pages.inventario_page import CriterioOrden
from pages.login_page import LoginPage


@pytest.mark.parametrize(
    "criterio, criterio_opuesto, por_precio, descendente",
    [
        pytest.param("az", "za", False, False, id="nombre-ascendente"),
        pytest.param("za", "az", False, True, id="nombre-descendente"),
        pytest.param("lohi", "hilo", True, False, id="precio-ascendente"),
        pytest.param("hilo", "lohi", True, True, id="precio-descendente"),
    ],
)
def test_ordenar_catalogo(
    page: Page,
    criterio: CriterioOrden,
    criterio_opuesto: CriterioOrden,
    por_precio: bool,
    descendente: bool,
) -> None:
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    leer_catalogo = inventario.precios_productos if por_precio else inventario.nombres_productos
    originales = leer_catalogo()
    assert len(set(originales)) >= 2
    esperados = sorted(originales, reverse=descendente)

    if originales == esperados:
        inventario.ordenar_por(criterio_opuesto)
        assert leer_catalogo() == sorted(originales, reverse=not descendente)

    inventario.ordenar_por(criterio)

    assert leer_catalogo() == esperados
