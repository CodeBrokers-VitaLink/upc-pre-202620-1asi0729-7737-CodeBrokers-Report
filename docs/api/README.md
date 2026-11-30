# VitaLink: comprobación de la API pública

La ejecución registrada el 28/11/2026 contiene diez peticiones al backend de Render. Los resultados y cuerpos completos se conservan en `public-results.json`; `openapi-public.json` es la copia del contrato obtenida durante esa ejecución.

## Reproducir en Postman

1. Importar `vitalink-public.postman_collection.json`.
2. Importar `vitalink-public.postman_environment.json` y seleccionarlo como entorno activo.
3. Ejecutar las peticiones individualmente o mediante Collection Runner. Los tests comparan el código real con el esperado.
4. Revisar los ejemplos guardados de cada petición para consultar las respuestas obtenidas el día de la comprobación. Las ejecuciones futuras pueden cambiar de resultado o contenido.

Las peticiones son anónimas. La única petición POST es un inicio de sesión con body vacío para verificar la validación, sin enviar credenciales. No se crean cuentas ni registros y no se cambian estados.

## Entorno local separado

`vitalink-local.postman_environment.json` apunta a `http://localhost:8080`. Está preparado para uso local, pero **no se ejecutó**. Iniciar primero el backend local y seleccionar ese entorno para realizar pruebas propias. Los ejemplos guardados en la colección proceden de Render y no acreditan resultados locales.

La variable `baseUrl` de la colección usa Render por defecto; el entorno seleccionado tiene precedencia. Verificar siempre la URL resuelta antes de ejecutar.

## Repetir la captura desde el repositorio

Desde la raíz:

```powershell
python scripts/check_public_api.py
```

El script utiliza la biblioteca estándar de Python y conexión HTTPS. Regenera los resultados, la copia de OpenAPI, la colección y ambos entornos. Antes de regenerar, guardar por separado cualquier edición manual o evidencia histórica que se quiera conservar. Los errores de transporte quedan registrados; no se convierten en respuestas HTTP exitosas.

## Cobertura y límites

- Swagger UI y OpenAPI: HTTP 200. Se comprobó la descarga, no la interacción de todos los controles de Swagger.
- Catálogos de clínicas y médicos: HTTP 200.
- IAM y Care sin sesión: HTTP 401 en usuario actual, alertas, mediciones y pacientes.
- Inicio de sesión vacío y colegiatura inválida: HTTP 400.
- No se ejecutó el éxito autenticado, Enrollment, creación de datos, cambios de estados ni aislamiento entre cuentas. Las capturas suministradas por el equipo se identifican por separado en 5.2.3.5 del informe.

El contrato descargado contiene 24 rutas y 30 operaciones. Para inspeccionar todas las operaciones, importar también `openapi-public.json` como definición OpenAPI en Postman; esa importación no significa que se hayan probado sus operaciones.

Los errores 400/401 capturados no están declarados en las respuestas de las operaciones correspondientes del OpenAPI actual. El contrato de sign-up declara 200, frente al 201 descrito históricamente en el informe; no se ejecutó sign-up. Estas discrepancias requieren correcciones en las anotaciones del backend y pruebas adicionales.

El registro conserva la codificación y el cuerpo original en Base64. Algunas respuestas 401 requirieron decodificación ISO-8859-1; los bytes originales permiten comprobar el mensaje sin perder sus caracteres.

## Ronda de lectura de TB2 del 29/11/2026

`openapi-tb2.json` es la respuesta de `GET /v3/api-docs` obtenida en Render. Documenta 25 rutas y 32 operaciones. Las dos operaciones adicionales frente al archivo del 28/11 son GET y POST para las simulaciones de emergencia del paciente.

`tb2-public-get-results.json` registra 18 consultas anónimas con marca UTC, URL, intentos y código HTTP. Los cuerpos de catálogos se resumen mediante conteos y nombres de campos. La ronda se limitó a GET. La sección 5.2.4.6 del informe relaciona las operaciones nuevas, las capturas de Swagger y los códigos observados.
