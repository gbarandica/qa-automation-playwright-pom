"""Pruebas aisladas de la coordinación de CompraFlow."""

from collections.abc import Iterator
from unittest.mock import Mock, call, patch

import pytest
from playwright.sync_api import Page

from datos import COMPRADOR, ESTANDAR
from flows.compra_flow import CompraFlow


@pytest.fixture
def crear_login() -> Iterator[Mock]:
    with patch("flows.compra_flow.LoginPage", autospec=True) as login:
        yield login


def test_compra_flow_completa_el_recorrido_sin_callback(crear_login: Mock) -> None:
    pagina = Mock(spec=Page)
    productos = ("Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt")
    login = crear_login.return_value
    inventario = login.abrir.return_value.iniciar_sesion.return_value
    carrito = inventario.abrir_carrito.return_value
    datos = carrito.continuar_compra.return_value
    resumen = datos.continuar.return_value

    resultado = CompraFlow(pagina).comprar(ESTANDAR, productos, COMPRADOR)

    crear_login.assert_called_once_with(pagina)
    login.abrir.assert_called_once_with()
    login.abrir.return_value.iniciar_sesion.assert_called_once_with(ESTANDAR.nombre, ESTANDAR.clave)
    assert inventario.method_calls == [
        call.agregar_al_carrito(productos[0]),
        call.agregar_al_carrito(productos[1]),
        call.abrir_carrito(),
    ]
    carrito.continuar_compra.assert_called_once_with()
    assert datos.method_calls == [call.llenar(COMPRADOR), call.continuar()]
    resumen.finalizar.assert_called_once_with()
    assert resultado is resumen.finalizar.return_value


def test_compra_flow_propaga_el_error_del_callback_sin_finalizar(crear_login: Mock) -> None:
    login = crear_login.return_value.abrir.return_value
    inventario = login.iniciar_sesion.return_value
    carrito = inventario.abrir_carrito.return_value
    resumen = carrito.continuar_compra.return_value.continuar.return_value
    error = RuntimeError("El total del resumen no coincide")
    validar_resumen = Mock(side_effect=error)

    with pytest.raises(RuntimeError) as excepcion:
        CompraFlow(Mock(spec=Page)).comprar(
            ESTANDAR, ("Sauce Labs Backpack",), COMPRADOR, validar_resumen
        )

    validar_resumen.assert_called_once_with(resumen)
    assert excepcion.value is error
    resumen.finalizar.assert_not_called()
