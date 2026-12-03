# Arquitectura del framework

La arquitectura concentra los detalles de interacción con SauceDemo y Restful-Booker para que los escenarios expresen acciones y resultados verificables.

```mermaid
flowchart TD
    UI["UI directa: login, carrito y ordenamiento"] --> PO["Seis Page Objects"]
    E2E["UI E2E: compra completa"] --> F["CompraFlow"]
    F --> PO
    PO --> P["Playwright Page"]
    INV["InventarioPage"] --> H["Encabezado"]
    PO -. incluye .-> INV
    H --> P
    P --> S["SauceDemo"]
    U["Pruebas unitarias"] --> F
    U --> M["Mocks de Page y de LoginPage con su cadena"]
    M -. sustituyen colaboradores .-> F
    L["Compra lineal original: referencia histórica"] --> P
    A["Pruebas API"] --> X["Fixtures API de contexto, token y limpieza"]
    A --> C["BookerClient"]
    A --> D["Datos de reserva tipados"]
    X --> C
    X --> R["APIRequestContext"]
    C --> R
    R --> B["Restful-Booker"]
```

## Responsabilidades

| Capa | Responsabilidad |
|---|---|
| Pruebas UI | Login, carrito y ordenamiento usan Page Objects directamente. La prueba de compra pasa una validación del resumen a `CompraFlow`. |
| Page Flow | `CompraFlow.comprar` coordina login, productos, carrito, datos del comprador, resumen y confirmación. Ejecuta el callback opcional antes de finalizar. |
| Page Objects | `LoginPage`, `InventarioPage`, `CarritoPage`, `CheckoutDatosPage`, `CheckoutResumenPage` y `CheckoutCompletoPage` encapsulan pantallas. Las transiciones devuelven el objeto de destino cuando corresponde. |
| Componentes | `Encabezado` agrupa título, contador y enlace del carrito. `InventarioPage` lo instancia y delega la apertura del carrito. |
| Unitarias y referencia | Las unitarias sustituyen `Page` y `LoginPage` con mocks para probar coordinación y propagación de errores. La compra lineal conserva los selectores y acciones directas de la plantilla como referencia histórica. |
| API | `BookerClient` recibe `APIRequestContext`, realiza autenticación y operaciones de reserva, y devuelve `APIResponse`. |
| Datos | `datos.py` concentra usuarios públicos y comprador. `api/datos_booking.py` tipa y genera reservas con apellido único y fechas coherentes. |
| Fixtures | `inicial/conftest.py` configura `data-test` y timeout de acción para pruebas con `page`. `tests_api/conftest.py` inyecta contexto HTTP y cliente, obtiene el token cuando se requiere y limpia reservas antes de liberar el contexto. |
| Configuración y evidencias | `pytest.ini` configura descubrimiento, URL de SauceDemo y reporte HTML autocontenido. El hook incorpora una captura al fallar `call` si existe `page`; si la captura falla, se añade un diagnóstico al reporte original. |

## Principios en el código

- **SRP.** `CheckoutDatosPage` se ocupa de la pantalla de datos, mientras el flujo coordina las transiciones.
- **Separation of Concerns.** La prueba fija el total esperado y el Page Object expone el elemento del resumen.
- **Encapsulation.** Los selectores residen en `pages/` y los endpoints de Restful-Booker en `BookerClient`.
- **Dependency Injection.** Las fixtures proveen `Page` y `APIRequestContext`. El escenario inyecta al flujo su callback de validación cuando lo necesita.
- **Composition.** `InventarioPage` compone `Encabezado` y `CompraFlow` encadena Page Objects.
- **DRY.** El encabezado centraliza los controles del carrito y los escenarios reutilizan los datos de prueba.
- **KISS.** Un cliente HTTP y fixtures de pytest cubren las cuatro operaciones API del reto.
- **YAGNI.** La implementación mantiene el alcance actual con un flujo de compra y un cliente para Restful-Booker.

Consulta la [matriz de pruebas](matriz-pruebas.md) y la [política de calidad](politica-calidad.md).
