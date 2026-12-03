# Política de arquitectura y calidad

**Cada prueba expresa un escenario independiente y delega la interacción con la aplicación a objetos de página, flujos o clientes API según corresponda.**

## Reglas

- Encapsula los localizadores en Page Objects y componentes, y los endpoints en clientes API.
- Mantén las aserciones funcionales en las pruebas. Si un flujo necesita comprobar un punto intermedio, recibe la validación del escenario como callback.
- Nombra los flujos por proceso de negocio y reutiliza componentes que representen controles compartidos.
- Mantén las pruebas independientes del orden de ejecución. Usa las esperas de Playwright y condiciones observables, sin pausas fijas.
- Registra los IDs de las reservas propias al obtenerlos. Comprueba la identidad sintética antes de borrar reservas pendientes.
- Conserva credenciales privadas y tokens fuera del código, los registros y las evidencias. Trata las trazas HTTP como material sensible.
- Libera cada contexto después de limpiar sus recursos. Informa los errores de teardown en su fase y conserva el fallo original si también falla la captura.
- Revisa código, evidencias y contenido preparado en Git antes de publicar cambios.

Las fixtures pueden validar condiciones técnicas de preparación o limpieza, como la obtención de un token válido o la respuesta de un borrado. Las pruebas comprueban el comportamiento funcional y sus contratos.

`tests_lineal/` conserva la compra original del taller como excepción histórica. Sus selectores, datos y acciones directas sirven para comparar el punto de partida con la estructura aplicada en los casos UI de `tests/`.
