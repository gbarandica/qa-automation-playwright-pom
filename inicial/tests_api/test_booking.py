"""Contratos funcionales de Restful-Booker."""

import pytest
from playwright.sync_api import APIResponse

from api.booker_client import BookerClient
from api.datos_booking import DatosReserva, generar_reserva


def _validar_json(respuesta: APIResponse) -> None:
    assert respuesta.headers.get("content-type", "").split(";")[0] == "application/json"


def _validar_reserva(cuerpo: object, datos: DatosReserva) -> None:
    assert isinstance(cuerpo, dict)
    assert cuerpo == datos
    assert type(cuerpo["depositpaid"]) is bool
    assert type(cuerpo["totalprice"]) is int


def test_api_001_autenticacion_exitosa(booker: BookerClient) -> None:
    """API-001 comprueba la respuesta de autenticación."""
    respuesta = booker.autenticar()
    assert respuesta.status == 200
    _validar_json(respuesta)
    try:
        cuerpo = respuesta.json()
    except ValueError:
        pytest.fail("La autenticación no devolvió JSON.", pytrace=False)

    if not isinstance(cuerpo, dict) or set(cuerpo) != {"token"}:
        pytest.fail(
            "La respuesta de autenticación debe contener la clave token.",
            pytrace=False,
        )
    token = cuerpo["token"]
    if not isinstance(token, str) or not token.strip():
        pytest.fail("El token debe ser una cadena no vacía.", pytrace=False)


def test_api_002_ciclo_de_vida_de_reserva(
    booker: BookerClient, token_booker: str, reservas_pendientes: dict[int, str]
) -> None:
    """API-002 crea, consulta y elimina su propia reserva."""
    datos = generar_reserva()
    creacion = booker.crear_reserva(datos)
    if not creacion.ok:
        pytest.fail(f"La creación devolvió HTTP {creacion.status}.")
    cuerpo = creacion.json()
    reserva_id = cuerpo.get("bookingid") if isinstance(cuerpo, dict) else None
    if type(reserva_id) is not int or reserva_id <= 0:
        pytest.fail("La creación no devolvió un bookingid entero positivo.")
    reservas_pendientes[reserva_id] = datos["lastname"]

    assert creacion.status == 200
    _validar_json(creacion)
    assert set(cuerpo) == {"bookingid", "booking"}
    _validar_reserva(cuerpo["booking"], datos)

    consulta = booker.consultar_reserva(reserva_id)
    assert consulta.status == 200
    _validar_json(consulta)
    _validar_reserva(consulta.json(), datos)

    eliminacion = booker.eliminar_reserva(reserva_id, token_booker)
    assert eliminacion.status == 201
    del reservas_pendientes[reserva_id]
    ausencia = booker.consultar_reserva(reserva_id)
    assert ausencia.status == 404
