"""Fixtures HTTP, autenticación y limpieza para Restful-Booker."""

from collections.abc import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

from api.booker_client import BookerClient


class _TokenBooker(str):
    """Oculta el token en la representación de variables locales."""

    def __repr__(self) -> str:
        return "<token oculto>"


@pytest.fixture
def contexto_booker(playwright: Playwright) -> Iterator[APIRequestContext]:
    """Crea y libera un contexto HTTP independiente por prueba."""
    contexto = playwright.request.new_context(
        base_url="https://restful-booker.herokuapp.com", timeout=15_000
    )
    try:
        yield contexto
    finally:
        contexto.dispose()


@pytest.fixture
def booker(contexto_booker: APIRequestContext) -> BookerClient:
    """Inyecta el contexto en el cliente."""
    return BookerClient(contexto_booker)


@pytest.fixture
def token_booker(booker: BookerClient) -> str:
    """Obtiene un token antes de que la prueba cree una reserva."""
    respuesta = booker.autenticar()
    if respuesta.status != 200:
        pytest.fail(f"Autenticación para API-002: HTTP {respuesta.status}.")
    try:
        cuerpo = respuesta.json()
    except ValueError:
        pytest.fail("La autenticación para API-002 no devolvió JSON.", pytrace=False)

    token = cuerpo.get("token") if isinstance(cuerpo, dict) else None
    if not isinstance(token, str) or not token.strip():
        pytest.fail(
            "La autenticación para API-002 no devolvió un token válido.",
            pytrace=False,
        )
    return _TokenBooker(token)


@pytest.fixture
def reservas_pendientes(
    booker: BookerClient, token_booker: str
) -> Iterator[dict[int, str]]:
    """Limpia únicamente IDs registrados con su apellido sintético."""
    pendientes: dict[int, str] = {}
    yield pendientes

    errores = []
    for reserva_id, apellido in pendientes.items():
        try:
            consulta = booker.consultar_reserva(reserva_id)
            if consulta.status == 404:
                continue
            if consulta.status != 200:
                raise RuntimeError(f"consulta previa HTTP {consulta.status}")
            cuerpo = consulta.json()
            if not isinstance(cuerpo, dict) or cuerpo.get("lastname") != apellido:
                raise RuntimeError("el apellido no coincide con el dato de prueba")

            eliminacion = booker.eliminar_reserva(reserva_id, token_booker)
            if eliminacion.status != 201:
                raise RuntimeError(f"eliminación HTTP {eliminacion.status}")
            verificacion = booker.consultar_reserva(reserva_id)
            if verificacion.status != 404:
                raise RuntimeError(f"consulta posterior HTTP {verificacion.status}")
        except Exception as error:
            errores.append(f"Reserva {reserva_id}: {error}")
    if errores:
        pytest.fail("Limpieza de reservas:\n" + "\n".join(errores), pytrace=False)
