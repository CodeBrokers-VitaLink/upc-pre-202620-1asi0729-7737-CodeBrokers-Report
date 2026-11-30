## 5.1. Software Configuration Management

### 5.1.1. Software Development Environment Configuration

Para el desarrollo de VitaLink se utilizarán diferentes herramientas de software que permitirán gestionar las actividades correspondientes al ciclo de vida del producto, incluyendo la gestión del proyecto, análisis de requisitos, diseño UX/UI, desarrollo de software, documentación, control de versiones y despliegue.

---

#### Project Management

Para la gestión del proyecto y organización del Product Backlog se utilizará **Trello** como herramienta de planificación y seguimiento. Esta permitirá organizar las actividades correspondientes a cada Sprint, distribuir responsabilidades entre los integrantes y visualizar el avance de las tareas del proyecto.

Asimismo, se utilizará **GitHub Issues** para registrar incidencias y actividades relacionadas directamente con los repositorios, permitiendo mantener trazabilidad sobre los cambios y tareas técnicas realizadas durante el desarrollo.

**Enlaces:**

- [Trello](https://trello.com/)
- [GitHub Issues](https://docs.github.com/en/issues)

---

#### Requirements Management

Para la gestión y análisis de requisitos se utilizarán **UXPressia** y **Miro** como herramientas de apoyo para la elaboración de diferentes artefactos relacionados con el entendimiento de los usuarios y la definición del producto.

**UXPressia** será utilizada para la elaboración de User Personas, Empathy Maps, User Journey Maps e Impact Maps, permitiendo representar las necesidades, comportamientos y objetivos de los usuarios de VitaLink.

**Miro** será utilizado como espacio de trabajo colaborativo para organizar ideas, realizar análisis visuales y desarrollar diferentes actividades relacionadas con el descubrimiento, definición y planificación del producto.

Los criterios de aceptación correspondientes a las User Stories y Technical Stories serán redactados utilizando **Gherkin**, permitiendo definir escenarios mediante la estructura Given-When-Then.

La documentación de requisitos será almacenada dentro del repositorio del Project Report utilizando archivos Markdown gestionados mediante GitHub.

**Enlaces:**

- [UXPressia](https://uxpressia.com/)
- [Miro](https://miro.com/)
- [Gherkin Documentation](https://cucumber.io/docs/gherkin/)

---

#### Product UX/UI Design

Para el diseño de la experiencia e interfaz de usuario de VitaLink se utilizará **Figma** como herramienta principal para la elaboración de Wireframes, Mock-ups y Prototypes.

Asimismo, **Miro** será utilizado como herramienta colaborativa para organizar flujos e ideas relacionadas con la experiencia del usuario.

Para la elaboración de diagramas complementarios se utilizará **Lucidchart**.

La Frontend Web Application seguirá los principios de Material Design y utilizará **Angular Material** como biblioteca de componentes para mantener consistencia visual entre las diferentes interfaces del producto.

**Enlaces:**

- [Figma](https://www.figma.com/)
- [Miro](https://miro.com/)
- [Lucidchart](https://www.lucidchart.com/)
- [Angular Material](https://material.angular.io/)
- [Material Design](https://m3.material.io/)


#### Software Development

La Landing Page utiliza HTML, CSS y JavaScript. La aplicación web utiliza Angular 22, TypeScript 6, Angular Material y ngx-translate. Para desarrollo local se instalan las dependencias con `npm ci` y se ejecuta `npm start`. El frontend local se abre en `http://localhost:4200` y consulta `http://localhost:8080/api/v1`.

El backend utiliza Java 26, Spring Boot 4.0.6, Spring Data JPA, Spring Security y SpringDoc OpenAPI. El repositorio incluye Maven Wrapper y una configuración de Docker Compose para ejecutar la API y MySQL 8.4 en local con `docker compose up --build`. El perfil de producción usa TiDB Cloud.

Los entornos de edición documentados son Visual Studio Code para web e informe, e IntelliJ IDEA para el backend.

Enlaces:

- <https://angular.dev/>
- <https://www.typescriptlang.org/>
- <https://www.java.com/>
- <https://spring.io/projects/spring-boot>
- <https://spring.io/projects/spring-data-jpa>
- <https://code.visualstudio.com/>
- <https://www.jetbrains.com/idea/>
- <https://nodejs.org/>
- <https://www.npmjs.com/>


#### Software Architecture and Database Design

Para la documentación de la arquitectura del software se utilizará Structurizr como referencia de modelado del C4 Model. Los diagramas de Contexto, Contenedores y Componentes del capítulo 4 se elaboran bajo la modalidad Diagram-as-Code con PlantUML y la biblioteca estándar C4-PlantUML, de modo que cada figura conserva su fuente versionada en el repositorio y puede regenerarse y auditarse.

Para la elaboración de diagramas UML y otros modelos visuales se utilizará Lucidchart, permitiendo representar componentes, relaciones y procesos del sistema.

Para el diseño y modelado de la base de datos se utilizará MySQL Workbench, permitiendo representar tablas, atributos, claves primarias, claves foráneas, restricciones y relaciones correspondientes al modelo de datos de VitaLink.

Enlaces:

- <https://structurizr.com/>
- <https://www.lucidchart.com/>
- <https://www.mysql.com/products/workbench/>


#### Software Documentation

El informe se mantiene en Markdown y se convierte a PDF con Pandoc y LuaLaTeX. El contrato REST se consulta en [Swagger UI](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html) o como [OpenAPI JSON](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs).

Enlaces:

- <https://www.markdownguide.org/>
- <https://swagger.io/specification/>
- <https://swagger.io/>

#### Software Version Control

Para el control de versiones y trabajo colaborativo se utilizarán **Git** y **GitHub**.

Git será utilizado como sistema distribuido de control de versiones, mientras que GitHub permitirá almacenar y administrar los diferentes repositorios del proyecto.

El equipo utilizará **GitFlow Workflow** para organizar las ramas de desarrollo, **Conventional Commits** para mantener un historial de modificaciones ordenado y **Semantic Versioning** para identificar las versiones liberadas de los productos de VitaLink.

**Enlaces:**

- [Git](https://git-scm.com/)
- [GitHub](https://github.com/)

---

### 5.1.2. Source Code Management

Los cuatro repositorios se gestionan con Git y se alojan en la organización [CodeBrokers-VitaLink](https://github.com/CodeBrokers-VitaLink).

| Repositorio | Contenido versionado |
|---|---|
| [Project Report](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report) | Informe Markdown, evidencias, diagramas y configuración de exportación. |
| [Landing Page](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page) | Sitio estático y accesos para médicos y familiares. |
| [Frontend Web Application](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend) | Aplicación Angular, recursos de traducción y configuración de Render. |
| [Backend RESTful API](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend) | Código Java, contrato generado por SpringDoc, Dockerfile y configuración de Render. |

El equipo utiliza un flujo basado en GitFlow. Las ramas `feature/…` parten de `develop` y se integran allí mediante Pull Request. `main` reúne los cambios destinados a publicación. El historial se consulta por commit y PR. Por ejemplo, la integración de observaciones del frontend pasó por el [PR #8 hacia develop](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/8) y el [PR #9 hacia main](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/9).

#En el corte del 29/11/2026 existen `main` y `develop` en los cuatro repositorios. Landing Page, Frontend y Backend tenían 5, 16 y 13 ramas públicas respectivamente. El flujo de integración se observa tanto en los PR 8 y 9 de Frontend y Backend como en los merges recientes de `develop` a `main`. El historial combina mensajes con prefijos como `feat:` y `fix:` con mensajes sin prefijo. SemVer, ramas de release y hotfix se conservan como convenciones del equipo. GitHub no devolvió etiquetas ni releases publicados para el corte consultado.

## 5.1.3. Source Code Style Guide & Conventions

Para mantener uniformidad, legibilidad y facilidad de mantenimiento en el código fuente de VitaLink, se establecieron convenciones de desarrollo para los diferentes lenguajes y tecnologías utilizados durante la implementación del proyecto.

La nomenclatura utilizada en el código será escrita en **inglés**, independientemente del lenguaje de programación empleado. Asimismo, se utilizarán nombres descriptivos que permitan identificar claramente la responsabilidad de variables, funciones, métodos, clases y componentes.

Estas convenciones tienen como objetivo asegurar una estructura organizada del código, facilitar la colaboración entre los integrantes del equipo y permitir un mantenimiento eficiente durante las diferentes etapas del desarrollo.

#### HTML

Para el desarrollo de interfaces web utilizando HTML se seguirán las siguientes convenciones:

- Se utilizarán nombres descriptivos en inglés para clases, identificadores y elementos personalizados.
- Se emplearán etiquetas semánticas de HTML5 para mantener una estructura clara y organizada del contenido.
- Se mantendrá una correcta jerarquía de encabezados utilizando etiquetas como `<h1>`, `<h2>` y `<h3>`.
- Se evitará el uso de nombres genéricos que no permitan identificar la finalidad del elemento.

Ejemplo:

```html
<section class="pricing-section">
```

En lugar de:

```html
<section class="section1">
```

Además, la estructura del documento HTML mantendrá una organización adecuada separando correctamente las diferentes secciones de la interfaz.

#### CSS

Para la definición de estilos mediante CSS se aplicarán las siguientes convenciones:

- Se utilizarán nombres descriptivos en inglés para clases y selectores.
- Se mantendrá una organización consistente de estilos según componentes o secciones de la aplicación.
- Se evitará la duplicación innecesaria de reglas CSS.
- Los nombres de clases deberán representar claramente la función del componente visual.

Ejemplo:

```css
.family-card

.pricing-container

.testimonial-section
```

En lugar de:

```css
.box1

.container2
```

Asimismo, se mantendrá una separación adecuada entre estilos generales, componentes y reglas responsive para facilitar futuras modificaciones.

#### JavaScript

Para el desarrollo con JavaScript se seguirán las siguientes convenciones:

- Se utilizarán nombres descriptivos en inglés para variables, funciones y objetos.
- Las funciones deberán representar claramente la acción que realizan.
- Se evitará la repetición de código mediante la reutilización de funciones.
- Se mantendrá una estructura organizada y modular.
- Se utilizarán comentarios únicamente cuando sean necesarios para explicar una lógica específica.

Ejemplo:

```javascript
toggleMenu()

validateForm()

calculateTotal()
```

En lugar de:

```javascript
function1()

data()
```

#### TypeScript

Para el desarrollo utilizando TypeScript se seguirán las siguientes convenciones:

- Se utilizarán nombres en inglés para interfaces, clases, tipos, variables y funciones.
- Las clases e interfaces utilizarán la nomenclatura PascalCase.
- Las variables y funciones utilizarán la nomenclatura camelCase.
- Se definirán correctamente los tipos de datos para mejorar la seguridad y comprensión del código.

Ejemplo:

```typescript
interface UserProfile {
}

class HealthRecord {
}

const userInformation = {};
```

Además, se mantendrá una estructura modular que facilite la escalabilidad y mantenimiento del sistema.

#### Java

Para el desarrollo de servicios backend utilizando Java se seguirán las convenciones recomendadas por Java Style Guide.

Las principales reglas serán:

- Utilizar PascalCase para nombres de clases.

Ejemplo:

```java
HealthService

UserController
```

- Utilizar camelCase para variables y métodos.

Ejemplo:

```java
getUserProfile()

calculateAppointment()
```

- Utilizar nombres descriptivos en inglés.
- Mantener una separación adecuada entre controladores, servicios, repositorios y entidades.
- Organizar los paquetes según la responsabilidad de cada componente.

Ejemplo:

```text
controller/

service/

repository/

entity/
```

Estas convenciones permitirán mantener una arquitectura organizada y facilitarán el mantenimiento del código backend durante las siguientes etapas del proyecto.

#### Convenciones de commits

Para mantener un historial organizado de modificaciones, los mensajes de commit seguirán una estructura basada en **Conventional Commits**.

Los principales tipos utilizados serán:

- **feat:** Utilizado para la incorporación de nuevas funcionalidades o componentes dentro del proyecto.

Ejemplo:

```text
feat: add pricing section
```

- **fix:** Utilizado para la corrección de errores o mejoras sobre funcionalidades existentes.

Ejemplo:

```text
fix: improve responsive layout
```

- **style:** Utilizado para cambios relacionados con estilos visuales y formato del código.

Ejemplo:

```text
style: update landing page styles
```

- **docs:** Utilizado para modificaciones relacionadas con documentación.

Ejemplo:

```text
docs: update project documentation
```

- **refactor:** Utilizado para reorganización o mejora del código sin modificar su comportamiento.

Ejemplo:

```text
refactor: improve component structure
```

La aplicación de estas convenciones permitirá mantener una estructura uniforme del código desarrollado, facilitando la colaboración entre integrantes, la revisión de cambios y el mantenimiento del proyecto VitaLink durante las diferentes etapas de implementación.

### 5.1.4. Software Deployment Configuration

| Componente | Plataforma y configuración | Acceso público |
|---|---|---|
| Landing Page | GitHub Pages publica el HTML, CSS y JavaScript estáticos del repositorio. | [Landing Page](https://codebrokers-vitalink.github.io/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/) |
| Frontend Web Application | Render Static Site. `npm ci && npm run build` con Node.js 24.21.0. Publica `dist/vitalink-frontend/browser`. | [Aplicación web](https://vitalink-frontend-963x.onrender.com/) |
| Backend RESTful API | Render Web Service con Docker, perfil `prod` y persistencia en TiDB Cloud. | [Swagger UI](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html) y [OpenAPI JSON](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs) |

El [Blueprint del frontend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/blob/603a17b/render.yaml) reescribe `/*` hacia `/index.html` para que Angular resuelva sus rutas al recargar. `environment.production.ts` apunta por HTTPS a la API de Render bajo `/api/v1`.

El [Blueprint del backend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/blob/cd9a8e9/render.yaml) configura `/v3/api-docs` como comprobación de salud y asigna el valor `validate` a `DATABASE_DDL_AUTO`. En Render se definen las variables `DATABASE_*` y `FRONTEND_ORIGIN`. Esta última indica el origen HTTPS autorizado del frontend, sin barra final. Las credenciales de TiDB se guardan en el entorno del backend.

La [guía de despliegue del backend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/blob/006d93c1a01b1d58428956f0cd87abe5f6206426/DEPLOYMENT.md) describe las tablas de observaciones y avisos y la configuración de correo con `RESEND_API_KEY` y `MAIL_FROM`. La aplicación consulta los avisos internos mediante la API. La comprobación pública de esta versión se registra en 5.2.4.7.


La configuración versionada del frontend fija Node.js 24.21.0 y publica `dist/vitalink-frontend/browser`. El Dockerfile del backend separa la compilación con Maven y el runtime Java 26; el comando de empaquetado omite las pruebas. El acceso público a Swagger y el resultado de los servicios se registran en 5.2.4.7. La revisión instalada se confirma con el identificador de despliegue del proveedor.
