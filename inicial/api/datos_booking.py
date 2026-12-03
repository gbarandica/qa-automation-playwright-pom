"""Datos sintéticos de reserva."""

from datetime import date, timedelta
from typing import TypedDict
from uuid import uuid4


class FechasReserva(TypedDict):
    """Fechas de la reserva en formato ISO."""

    checkin: str
    checkout: str


class DatosReserva(TypedDict):
    """Cuerpo JSON de una reserva."""

    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: FechasReserva
    additionalneeds: str


def generar_reserva() -> DatosReserva:
    """Genera una reserva sintética con un apellido único."""
    entrada = date.today() + timedelta(days=7)
    return {
        "firstname": "Prueba",
        "lastname": f"QA{uuid4().hex}",
        "totalprice": 125,
        "depositpaid": True,
        "bookingdates": {
            "checkin": entrada.isoformat(),
            "checkout": (entrada + timedelta(days=2)).isoformat(),
        },
        "additionalneeds": "Breakfast",
    }
