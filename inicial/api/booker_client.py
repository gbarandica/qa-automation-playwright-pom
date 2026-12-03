"""Operaciones HTTP de Restful-Booker."""

from os import getenv

from playwright.sync_api import APIRequestContext, APIResponse, Error

from api.datos_booking import DatosReserva


class BookerClient:
    """Usa un contexto HTTP administrado por quien llama."""

    def __init__(self, contexto: APIRequestContext) -> None:
        self._contexto = contexto

    def autenticar(self) -> APIResponse:
        """Solicita un token con las credenciales públicas de demostración."""
        try:
            return self._contexto.post(
                "/auth",
                data={
                    "username": getenv("BOOKER_USERNAME", "admin"),
                    "password": getenv("BOOKER_PASSWORD", "password123"),
                },
            )
        except Error as error:
            raise RuntimeError(
                f"Playwright falló en POST /auth ({type(error).__name__})."
            ) from None

    def crear_reserva(self, datos: DatosReserva) -> APIResponse:
        """Envía una reserva como JSON y devuelve la respuesta."""
        return self._contexto.post(
            "/booking", data=datos, headers={"Accept": "application/json"}
        )

    def consultar_reserva(self, reserva_id: int) -> APIResponse:
        """Consulta una reserva por ID y solicita JSON."""
        return self._contexto.get(
            f"/booking/{reserva_id}", headers={"Accept": "application/json"}
        )

    def eliminar_reserva(self, reserva_id: int, token: str) -> APIResponse:
        """Elimina una reserva con el token en la cabecera Cookie."""
        try:
            return self._contexto.delete(
                f"/booking/{reserva_id}", headers={"Cookie": f"token={token}"}
            )
        except Error as error:
            raise RuntimeError(
                f"Playwright falló en DELETE /booking/{reserva_id} "
                f"({type(error).__name__})."
            ) from None
