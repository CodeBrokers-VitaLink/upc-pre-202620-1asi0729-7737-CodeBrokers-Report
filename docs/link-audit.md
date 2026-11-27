# Auditoría de enlaces

Fecha: 27 de noviembre de 2026 (America/Lima).
Rama: `feature/fix-links`, creada desde `origin/develop`.

## Alcance y resultados

Se comprobaron por HTTP GET anónimo las 95 URL únicas que permanecen en los archivos Markdown del reporte, incluidas las imágenes remotas. El JSON conserva las ubicaciones exactas, códigos HTTP, redirecciones y consultas alternativas a la API de GitHub. No se ejecutó el código de las aplicaciones ni se comprobó la reproducción de los videos. HTTP 200 de una aplicación JavaScript, Trello, OneDrive o YouTube solo confirma la respuesta de la página.

- 61 URL respondieron sin una barrera de acceso detectada.
- 12 requieren autenticación: nueve videos de SharePoint y tres variantes de la URL base del backend. Swagger y OpenAPI sí responden HTTP 200; las URL base de API no son páginas de navegación y se conservan como referencia técnica.
- 21 devolvieron errores HTTP: 18 respuestas 504 de GitHub y tres 403 (Lucidchart, npm y MySQL). La API de GitHub confirmó con HTTP 200 los 14 destinos de repositorios, revisiones, README y pull requests; los cuatro adjuntos restantes siguen pendientes. No se sustituyeron destinos válidos por errores temporales o bloqueos automáticos.
- Una invitación a Trello requiere revisión manual: redirige a la aceptación del tablero. La respuesta no confirma que un evaluador pueda ver el contenido.

## Correcciones

Se normalizaron enlaces LaTeX, URL entre corchetes y URL aisladas a enlaces Markdown. Se añadió un filtro de Pandoc que convierte siete referencias a archivos Markdown en destinos internos del PDF, conservando su navegación dentro del repositorio. Se sustituyeron dos imágenes remotas por sus archivos locales con el mismo nombre y se corrigieron dos caracteres de retroceso que impedían compilar comandos de figuras.

La inspección del AST de Pandoc comprobó que las siete referencias internas tienen un encabezado de destino y que no quedan enlaces locales a `.md` en la salida. Los destinos locales referenciados mediante enlaces Markdown existen, tomando en cuenta la raíz usada por Pandoc para los recursos.

## Pendientes que requieren al propietario

1. Compartir los nueve videos de SharePoint con los evaluadores, o facilitar enlaces públicos equivalentes. Cambiar la sintaxis no concede acceso a los archivos.
2. El usuario proporcionó los enlaces de Walter y Jesús y se incorporaron (HTTP 200). Ambos son idénticos y su identificador de archivo coincide con la redirección del enlace de Samir. Sigue pendiente confirmar si es una grabación conjunta o aportar destinos distintos.
3. Confirmar acceso al tablero del Sprint 2 sin aceptar una invitación y reproducir los videos de OneDrive y YouTube.
4. Reintentar los cuatro adjuntos de GitHub y los tres sitios que bloquearon la consulta automática.

## PDF adjunto

El PDF histórico AV2 tiene 163 páginas y cero anotaciones URI. Se inspeccionaron sus URL impresas; varias están partidas entre líneas. No se modificó el PDF original. La auditoría HTTP corresponde al reporte actual de develop, que tiene contenido posterior y referencias diferentes; no equivale a comprobar todas las referencias históricas del PDF. No debe afirmarse que todos los enlaces o entregables externos están verificados.

La compilación de comprobación con Pandoc y LuaLaTeX produjo un PDF de 169 páginas con 136 anotaciones URI y 96 enlaces internos (incluido el índice). Se renderizó e inspeccionó una página con las referencias internas corregidas. Esta comprobación se centró en los enlaces; no constituye una revisión visual completa de las 169 páginas. La última actualización de las URL de Walter y Jesús se validó por HTTP y en el AST; requiere regenerar el PDF para incorporarla. Se conserva el nombre de salida configurado originalmente en el proyecto (`build/...-av1.pdf`); debe ajustarse a la entrega correspondiente antes de publicar.

## Repetir la comprobación

```powershell
python scripts/check_links.py
pandoc --sandbox --defaults=config/defaults.yaml
```

El comprobador usa la biblioteca estándar de Python. La opción `--pdf` incorpora las anotaciones URI de un PDF; necesita `pypdf` y no reconstruye URL impresas partidas entre líneas.

## Inventario completo de las fuentes actuales

| URL | HTTP | Estado | Evidencia alternativa |
| --- | --- | --- | --- |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page> | 504 | http_error | GitHub API: 200 |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQA0xm_R49h-S7n7giEPP82lASrhM583AT2tZREqNETnfvg?e=oIAk67&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6IlZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQDFXnVTDQW-Sp-D3G4LMmepAdvmKT8u_c9MesKZdyM6g80?e=uF1EFZ&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6IlZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQA7mTw30hvuRoB3jTM3rCRjAVzLuNLTn_7QsYr_NJy8ma4?e=Z4cyed&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6IlZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQBilX5veLGqTqC8ge0Z80C6AZOQAVVrLkBm6hlFPV9koI4?e=yxCXuz&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6IlZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQDlNf-extLYQKFHupoZ22aCATzPIGBZMMI3y3gea6Do8Cc?e=14eYo4&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6IlZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQDdGkgM0zNvSKqsmHnPdZ8pAfVOkRax_0SMdCOlm96YeT8?e=7RNaaQ&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6IlZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://trello.com/b/2CSflHnr> | 200 | reachable |  |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/tree/01adf182c409005f550bc88eafdd055625116dc5> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/tree/53badd467edd274128be7d89b087023b05e2eccd> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/tree/13db8d940ea800ee84b1956cb3ac7c2c101d8227> | 504 | http_error | GitHub API: 200 |
| <https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs> | 200 | reachable |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQCPQT4LsLiRR4JCkfWa232UAVSPK-NeCDNGllI7seUJNVs?e=dTaqom&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://trello.com/> | 200 | reachable |  |
| <https://docs.github.com/en/issues> | 200 | reachable |  |
| <https://uxpressia.com/> | 200 | reachable |  |
| <https://miro.com/> | 200 | reachable |  |
| <https://cucumber.io/docs/gherkin/> | 200 | reachable |  |
| <https://www.figma.com/> | 200 | reachable |  |
| <https://www.lucidchart.com/> | 403 | http_error |  |
| <https://material.angular.io/> | 200 | reachable |  |
| <https://m3.material.io/> | 200 | reachable |  |
| <https://angular.dev/> | 200 | reachable |  |
| <https://www.typescriptlang.org/> | 200 | reachable |  |
| <https://www.java.com/> | 200 | reachable |  |
| <https://spring.io/projects/spring-boot> | 200 | reachable |  |
| <https://spring.io/projects/spring-data-jpa> | 200 | reachable |  |
| <https://code.visualstudio.com/> | 200 | reachable |  |
| <https://www.jetbrains.com/idea/> | 200 | reachable |  |
| <https://nodejs.org/> | 200 | reachable |  |
| <https://www.npmjs.com/> | 403 | http_error |  |
| <https://structurizr.com/> | 200 | reachable |  |
| <https://www.mysql.com/products/workbench/> | 403 | http_error |  |
| <https://www.markdownguide.org/> | 200 | reachable |  |
| <https://swagger.io/specification/> | 200 | reachable |  |
| <https://swagger.io/> | 200 | reachable |  |
| <https://git-scm.com/> | 200 | reachable |  |
| <https://github.com/> | 200 | reachable |  |
| <https://codebrokers-vitalink.github.io/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/> | 200 | reachable |  |
| <https://github.com/user-attachments/assets/87b3ec15-9caa-4c99-a88b-d61961d2e89c> | 504 | http_error |  |
| <https://github.com/user-attachments/assets/58229ef4-7fb6-4070-b245-ce89d18eedf0> | 504 | http_error |  |
| <https://github.com/user-attachments/assets/d1c5bd44-d8aa-45b5-9120-ea35d56b9945> | 504 | http_error |  |
| <https://github.com/user-attachments/assets/db69ab32-a093-4110-88ee-683fa27a2888> | 504 | http_error |  |
| <https://trello.com/b/uWEShiCR/sprint-codebrokers> | 200 | reachable |  |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/compare/main...develop> | 200 | reachable |  |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/compare/main...develop> | 200 | reachable |  |
| <https://trello.com/invite/b/6ac828aceaa0c53fc0e4235d/ATTI73a3e020cdfa31f843e5d02719051bfd102F8A9B/sprint-2> | 200 | manual_review |  |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend> | 504 | http_error | GitHub API: 200 |
| <https://vitalink-frontend.vercel.app/> | 200 | reachable |  |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/3> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/6> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/blob/main/README.md> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/blob/main/README.md> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend> | 504 | http_error | GitHub API: 200 |
| <https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/> | 401 | authentication_required |  |
| <https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html> | 200 | reachable |  |
| <https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com> | 401 | authentication_required |  |
| <https://vitalink-frontend-963x.onrender.com/> | 200 | reachable |  |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/7d77b42> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/a99d9a4> | 504 | http_error | GitHub API: 200 |
| <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/8> | 504 | http_error | GitHub API: 200 |
| <https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/api/v1> | 401 | authentication_required |  |
| <https://1drv.ms/v/c/9e13d0eade016b07/IQAqH7X7AYghQ47YV-ZZ7aDXAZGFm_isOtLDK3q0cBdUYrs?e=QaZCrS> | 200 | reachable |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQAJFavVDORkSraHA3bw9rVTAXQ_TWlbOHQPbGsZiEqWq5s?e=EpfTOw&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://upcedupe-my.sharepoint.com/:v:/g/personal/u202312348_upc_edu_pe/IQA1z0yuuBWNT68OJPFQLltoAefx8zCo_Q9I8aBkc9vQ1t8?e=KXAjCA&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D> | 200 | authentication_required |  |
| <https://youtu.be/5JlglHJSMBs> | 200 | reachable |  |
| <https://angular.dev/style-guide> | 200 | reachable |  |
| <https://angular.dev/guide/routing> | 200 | reachable |  |
| <https://c4model.com/> | 200 | reachable |  |
| <https://www.carepredict.com/> | 200 | reachable |  |
| <https://www.conventionalcommits.org/en/v1.0.0/> | 200 | reachable |  |
| <https://cucumber.io/docs/gherkin/reference/> | 200 | reachable |  |
| <https://docs.docker.com/> | 200 | reachable |  |
| <https://www.doctoralia.pe/> | 200 | reachable |  |
| <https://nvie.com/posts/a-successful-git-branching-model/> | 200 | reachable |  |
| <https://google.github.io/styleguide/javaguide.html> | 200 | reachable |  |
| <https://google.github.io/styleguide/tsguide.html> | 200 | reachable |  |
| <https://www.iduam.com/> | 200 | reachable |  |
| <https://www.nngroup.com/articles/ten-usability-heuristics/> | 200 | reachable |  |
| <https://www.omg.org/spec/UML/2.5.1/> | 200 | reachable |  |
| <https://spec.openapis.org/oas/latest.html> | 200 | reachable |  |
| <https://www.who.int/news-room/fact-sheets/detail/ageing-and-health> | 200 | reachable |  |
| <https://docs.pingcap.com/tidbcloud/> | 200 | reachable |  |
| <https://semver.org/> | 200 | reachable |  |
| <https://render.com/docs> | 200 | reachable |  |
| <https://resend.com/docs/api-reference/emails/send-email> | 200 | reachable |  |
| <https://scrumguides.org/scrum-guide.html> | 200 | reachable |  |
| <https://swagger.io/tools/swagger-ui/> | 200 | reachable |  |
| <https://docs.spring.io/spring-boot/index.html> | 200 | reachable |  |
| <https://docs.spring.io/spring-data/jpa/reference/> | 200 | reachable |  |
| <https://docs.spring.io/spring-security/reference/> | 200 | reachable |  |
| <https://springdoc.org/> | 200 | reachable |  |
| <https://www.w3.org/TR/2018/REC-WCAG21-20180605/> | 200 | reachable |  |
| <https://onedrive.live.com/?photosData=%2Fshare%2F9E13D0EADE016B07%21sfbb51f2a880143218ed857e659eda0d7%3Fithint%3Dvideo%26e%3DQaZCrS%26migratedtospo%3Dtrue&cid=9E13D0EADE016B07&redeem=aHR0cHM6Ly8xZHJ2Lm1zL3YvYy85ZTEzZDBlYWRlMDE2YjA3L0lRQXFIN1g3QVlnaFE0N1lWLVpaN2FEWEFaR0ZtX2lzT3RMREszcTBjQmRVWXJzP2U9UWFaQ3JT&view=8> | 200 | reachable | URL proporcionada por el usuario para Walter y Jesús |
