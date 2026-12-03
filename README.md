# QA Automation con Playwright · Clase 44

Framework híbrido de pruebas para el reto de Page Object Model y Page Flow del diplomado de QA Automatización. El ejercicio transforma una compra lineal en un flujo reutilizable y añade el bonus API.

- [SauceDemo](https://www.saucedemo.com/) cubre login, carrito, ordenamiento y compra.
- [Restful-Booker](https://restful-booker.herokuapp.com/apidoc/index.html) cubre autenticación y el ciclo de vida de una reserva.
- Python, Playwright para UI y HTTP, pytest para ejecución y pytest-html para evidencias.

## Arquitectura

Seis Page Objects encapsulan las pantallas de SauceDemo. El componente `Encabezado` agrupa controles compartidos y `CompraFlow` coordina la compra. `BookerClient` encapsula el acceso HTTP y recibe un `APIRequestContext` por prueba. Las pruebas contienen las aserciones funcionales.

Consulta la [arquitectura](docs/arquitectura.md), la [matriz de pruebas](docs/matriz-pruebas.md) y la [política de calidad](docs/politica-calidad.md).

```text
.
├── README.md
├── requirements.txt
├── constraints.txt
├── .gitignore
├── docs/
│   ├── arquitectura.md
│   ├── matriz-pruebas.md
│   └── politica-calidad.md
└── inicial/
    ├── conftest.py
    ├── datos.py
    ├── pytest.ini
    ├── api/
    ├── flows/
    ├── pages/
    │   └── components/
    ├── tests/
    ├── tests_api/
    ├── tests_lineal/
    ├── tests_unitarios/
    └── reportes/              # local, ignorado por Git
```

`pages/` modela pantallas y componentes, `flows/` coordina procesos y `api/` reúne transporte HTTP y datos de reserva. `tests/` contiene UI funcional, `tests_api/` cubre el contrato HTTP, `tests_unitarios/` aísla la coordinación del flujo y `tests_lineal/` conserva el ejemplo original.

## Instalación en Windows

Requisitos previos: Git, PowerShell, Python y acceso HTTPS a las aplicaciones públicas. El material original indica Python 3.10 o superior. La versión validada para esta entrega es **Python 3.14.8** con pytest 9.2.0, pytest-playwright 0.10.0, pytest-html 4.2.0 y Playwright 1.65.3.

En PowerShell, clona y configura desde la raíz del repositorio:

```powershell
git clone https://github.com/gbarandica/qa-automation-playwright-pom.git
Set-Location qa-automation-playwright-pom
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt -c constraints.txt
python -m pip check
$env:PLAYWRIGHT_BROWSERS_PATH = '0'
python -m playwright install chromium
```

[constraints.txt](constraints.txt) fija las dependencias directas y Playwright para reproducir las versiones validadas. La resolución de otras dependencias transitivas sigue abierta. También puedes invocar `.venv\Scripts\python.exe` desde la raíz o `..\.venv\Scripts\python.exe` desde `inicial/` si no activas el entorno.

| Variable | Uso |
|---|---|
| `PLAYWRIGHT_BROWSERS_PATH` | Usa `0` en la instalación y en las ejecuciones con Chromium para apuntar a la misma instalación de navegador. Los casos solo API y unitarios prescinden de Chromium. |
| `NODE_OPTIONS` | Si el driver en Windows no reconoce la cadena TLS y la CA de confianza está en el almacén del sistema, usa `$env:NODE_OPTIONS = "$env:NODE_OPTIONS --use-system-ca".Trim()`. Este ajuste mantiene la verificación TLS. |
| `BOOKER_USERNAME`, `BOOKER_PASSWORD` | Sobrescriben las credenciales públicas de demostración usadas por defecto. Configúralas en la sesión si hace falta y mantén sus valores privados fuera de Git. |

## Ejecución y evidencias

Desde la raíz, ejecuta `Set-Location inicial`. Los comandos siguientes suponen que `.venv` está activa y se ejecutan desde `inicial/`.

```powershell
# Suite completa
python -m pytest --html=reportes/reporte-hibrido.html
# UI funcional
python -m pytest tests --html=reportes/reporte-ui.html
# API, unitarias y referencia lineal por separado
python -m pytest tests_api --html=reportes/reporte-api-local.html
python -m pytest tests_unitarios --html=reportes/reporte-unitario.html
python -m pytest tests_lineal --html=reportes/reporte-lineal.html
# Solo descubrimiento, sin generar ni sobrescribir reportes
python -m pytest --collect-only -q -o addopts=
# Diagnóstico por fase de pytest
python -m pytest --durations=15 --html=reportes/reporte-diagnostico.html
```

pytest-html genera reportes autocontenidos en `inicial/reportes/`. Sin `--html`, pytest usa `reportes/reporte.html`. Si falla la fase `call` y existe una fixture `page`, el hook adjunta una captura de página completa. El fallo intencional histórico conserva un ejemplo de esta evidencia.

Si el navegador tiene problemas al abrir un reporte mediante `file://` en rutas con acentos, sirve solo el directorio de reportes desde `inicial/` y abre el reporte en el navegador. Detén el servidor con Ctrl+C.

```powershell
python -m http.server 8000 --bind 127.0.0.1 --directory reportes
Start-Process 'http://127.0.0.1:8000/reporte-final.html'
```

Ejecuta `Start-Process` en otra consola mientras el servidor está activo.

## Datos, resultados y límites

SauceDemo usa cuentas públicas de práctica y datos de comprador de prueba. API-002 genera una reserva con apellido único, registra su ID y comprueba la eliminación mediante una consulta que devuelve `404`. Si el escenario falla, el teardown comprueba la identidad de cualquier reserva pendiente antes de borrarla y libera el contexto HTTP.

La regresión de diagnóstico del código funcional `b4f2477` obtuvo **13 aprobadas en 152,70 s**: ocho funcionales UI, dos funcionales API, dos unitarias y una lineal. Se conservan localmente el reporte final, su captura real y la evidencia histórica del fallo intencional.

- Los servicios de práctica son públicos y compartidos. El setup UI mostró latencia variable y su causa exacta sigue abierta.
- La pérdida de la respuesta de alta antes de obtener el ID impide identificar con seguridad una reserva para limpiarla.
- Las trazas HTTP opcionales de Playwright pueden contener información de autenticación. La validación se ejecutó con el trazado desactivado.
- Las capturas del hook se limitan a la fase `call` cuando hay `page`.
- `pytest-playwright` 0.10.0 emite `PytestRemovedIn10Warning` en pytest 9.2.0 por su fixture de respaldo `base_url`.

La suite usa métodos orientados a intención, localizadores estables, composición, inyección de dependencias y pruebas independientes. Las reglas y la excepción de la prueba lineal están en la [política de calidad](docs/politica-calidad.md).

## Referencias y atribución

El kit y la consigna originales de la Clase 44 proceden del material del profesor publicado por [MarioJArrieta](https://github.com/MarioJArrieta/clase44-framework-pom-saucedemo). Esta implementación corresponde al desarrollo del reto y preserva la prueba lineal de la plantilla. Consulta también la [referencia de Playwright para Python](https://playwright.dev/python/) y la [documentación de pytest](https://docs.pytest.org/).
