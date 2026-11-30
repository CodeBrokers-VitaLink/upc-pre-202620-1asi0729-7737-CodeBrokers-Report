## 5.2. Landing Page, Services & Applications Implementation

### 5.2.1. Sprint 1

Durante el Sprint 1, el equipo CodeBrokers se enfocó en desarrollar la primera versión funcional de la Landing Page de VitaLink y su integración inicial con el frontend en Angular.

El objetivo principal fue comunicar la propuesta de valor del producto, mostrando cómo VitaLink permite realizar un monitoreo preventivo del adulto mayor mediante alertas inteligentes y facilitar la comunicación entre familiares y profesionales de salud.

Durante este Sprint se desarrollaron las primeras secciones visuales del producto, aplicando los criterios definidos durante la etapa de diseño UX/UI y preparando la primera versión desplegada de la Landing Page en un entorno público.

#### 5.2.1.1. Sprint Planning 1

Durante el Sprint Planning 1, el equipo definió como objetivo principal desarrollar y desplegar la primera versión funcional de la Landing Page de VitaLink. Para ello, se seleccionaron las User Stories US-01 a US-10 de la épica EP-01 Captación y Confianza, que suman **10 Story Points**, igual a la velocidad definida para el inicio del proyecto.

*Criterio de estimación.* Las historias de EP-01 son secciones estáticas de la Landing Page, de complejidad y riesgo similares y sin dependencias de backend. Por ello se estimaron de forma relativa con 1 Story Point cada una (aproximadamente 3 horas de trabajo por historia). Las cinco tareas habilitadoras T11 a T15 (diseño responsivo, revisión UX/UI, documentación, integración y despliegue) suman 14 horas adicionales y se ejecutan en apoyo del Sprint Goal. Esta estimación se refinó durante el Sprint Planning y se registra en el historial de versiones del informe.

\begingroup
\footnotesize
\begin{longtable}{|p{0.26\textwidth}|p{0.64\textwidth}|}
\caption{Sprint Planning 1}\\
\hline
\textbf{Sprint \#} & \textbf{Sprint 1} \\ \hline
\endhead
\textbf{Sprint Planning Background} & \\ \hline
\textbf{Date} & 2026-09-01 \\ \hline
\textbf{Time} & 7:00 PM \\ \hline
\textbf{Location} & Reunión virtual mediante Discord \\ \hline
\textbf{Prepared By} & Deiby Vargas \\ \hline
\textbf{Attendees (to planning meeting)} & Fernando Contreras, Pablo Martinez, Yazid Said, Kirk Quiliano, Deiby Vargas \\ \hline
\textbf{Sprint 0 Review Summary} & Al tratarse del primer Sprint del proyecto, no existe un Sprint anterior para realizar una revisión de resultados. El equipo inicia tomando como base los artefactos desarrollados durante Requirements Elicitation, Requirements Specification y Product Design. \\ \hline
\textbf{Sprint 0 Retrospective Summary} & Al no existir un Sprint previo, no se cuenta con una retrospectiva anterior. Como punto inicial, el equipo acordó utilizar GitFlow para el trabajo colaborativo, Trello para el seguimiento de tareas y GitHub para el control de versiones y la revisión de cambios. \\ \hline
\textbf{Sprint Goal \& User Stories} & \\ \hline
\textbf{Sprint 1 Goal} & Nuestro enfoque está en desarrollar y publicar una primera versión funcional, responsive y accesible de la Landing Page de VitaLink. Creemos que esto permitirá que profesionales de salud, familiares y adultos mayores comprendan la propuesta de valor del producto. Esto se confirmará cuando la Landing Page se encuentre desplegada públicamente e incluya las funcionalidades definidas en las User Stories US-01 a US-10 de la épica EP-01. \\ \hline
\textbf{Sprint 1 Velocity} & 10 Story Points \\ \hline
\textbf{Sum of Story Points} & 10 Story Points (US-01 a US-10) \\ \hline
\end{longtable}
\endgroup

#### 5.2.1.2. Aspect Leaders and Collaborators

Durante el Sprint 1 se definieron los principales aspectos del desarrollo de la primera versión funcional de la Landing Page de VitaLink. Para cada aspecto se asignó un integrante como **Leader (L)**, responsable principal de dirigir y supervisar su desarrollo, mientras que los demás participaron como **Collaborators (C)**.

\begingroup
\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{longtable}{|p{0.15\textwidth}|p{0.13\textwidth}|p{0.13\textwidth}|p{0.14\textwidth}|p{0.11\textwidth}|p{0.12\textwidth}|p{0.13\textwidth}|}
\caption{Aspect Leaders and Collaborators del Sprint 1}\\
\hline
\textbf{Team Member} & \textbf{GitHub Username} & \textbf{Structure \& Hero} & \textbf{Benefits, Alerts \& Privacy} & \textbf{Responsive UI} & \textbf{Sprint Docs} & \textbf{Deployment \& Integration} \\ \hline
\endhead
Fernando Contreras & FernSkibidi69 & C & C & C & & C \\ \hline
Pablo Martinez & Delzekl & C & C & C & C & \\ \hline
Yazid Said & BL4Z3K4D & L & L & L & & C \\ \hline
Kirk Quiliano & Kirkcito & & C & & L & C \\ \hline
Deiby Vargas & poluxbinPe & C & & C & C & L \\ \hline
\end{longtable}
\endgroup

**L:** Leader | **C:** Collaborator

#### 5.2.1.3. Sprint Backlog 1

Las 15 tareas del Sprint 1 (T01 a T15) se encuentran en estado **Done**, completadas y desplegadas. Las tareas T01 a T10 desarrollan cada una la User Story indicada. Las tareas T11 a T15 son habilitadoras: apoyan de forma transversal a US-01 a US-10 y al Sprint Goal.

**Sprint Board:** Trello  
**URL pública:** <https://trello.com/b/uWEShiCR/sprint-codebrokers>



\includegraphics[width=0.7\linewidth]{assets/sprint1.png}



\begin{figure}[htbp]
\centering
\includegraphics[width=\linewidth,height=0.8\textheight,keepaspectratio]{assets/SpringTrello.png}
\caption{Sprint Board 1 en Trello con las tareas T01 a T15 en estado Done}
\end{figure}

\begin{landscape}
\begingroup
\small
\setlength{\tabcolsep}{4pt}
\begin{longtable}{|p{0.05\textwidth}|p{0.05\textwidth}|p{0.16\textwidth}|p{0.045\textwidth}|p{0.12\textwidth}|p{0.27\textwidth}|p{0.05\textwidth}|p{0.07\textwidth}|p{0.05\textwidth}|}
\caption{Sprint Backlog 1}\\
\hline
\textbf{Sprint \#} & \textbf{Story Id} & \textbf{Story Title} & \textbf{Task Id} & \textbf{Task Title} & \textbf{Task Description} & \textbf{Est. (h)} & \textbf{Assigned To} & \textbf{Status} \\ \hline
\endfirsthead
\hline
\textbf{Sprint \#} & \textbf{Story Id} & \textbf{Story Title} & \textbf{Task Id} & \textbf{Task Title} & \textbf{Task Description} & \textbf{Est. (h)} & \textbf{Assigned To} & \textbf{Status} \\ \hline
\endhead

1 & US-01 & Entender la propuesta de valor en segundos & T01 & Implement Hero section & Implementar la sección inicial mostrando la propuesta de valor. & 3 & Yazid Said & \textbf{Done} \\ \hline
1 & US-02 & Confiar antes de registrar datos de pacientes & T02 & Implement security section & Contenido sobre cifrado y privacidad de datos. & 3 & Pablo Martinez & \textbf{Done} \\ \hline
1 & US-03 & Solicitar información antes de registrarse & T03 & Implement contact section & Formulario para solicitar información corporativa. & 3 & Fernando Contreras & \textbf{Done} \\ \hline
1 & US-04 & Unirme como proveedor de salud & T04 & Implement healthcare CTA & Call to Action para el registro clínico de proveedores. & 3 & Yazid Said & \textbf{Done} \\ \hline
1 & US-05 & Ver un ejemplo de cómo funciona una alerta & T05 & Implement alert example & Diseño visual simulado de una alerta y su paciente. & 3 & Pablo Martinez & \textbf{Done} \\ \hline
1 & US-06 & Entender el beneficio sin llamadas constantes & T06 & Implement family benefits & Sección sobre el monitoreo remoto automático. & 3 & Fernando Contreras & \textbf{Done} \\ \hline
1 & US-07 & Confiar en quién ve los datos de salud & T07 & Implement family privacy & Explicación de acceso por roles y visibilidad de los datos de salud. & 3 & Pablo Martinez & \textbf{Done} \\ \hline
1 & US-08 & Conocer cómo funciona antes de crear cuenta & T08 & Implement how-it-works & Sección explicativa de los pasos de captura de datos. & 3 & Yazid Said & \textbf{Done} \\ \hline
1 & US-09 & Entender la plataforma sin tecnicismos & T09 & Adapt content & Redacción de textos en lenguaje accesible. & 2 & Kirk Quiliano & \textbf{Done} \\ \hline
1 & US-10 & Ver qué esperar antes de registrarse & T10 & Implement dashboard preview & Imágenes previas de las interfaces familiares. & 3 & Yazid Said & \textbf{Done} \\ \hline
1 & US-01 a US-10 (transversal) & Habilitadora & T11 & Responsive design & CSS y Media Queries para dispositivos móviles. & 4 & Fernando Contreras & \textbf{Done} \\ \hline
1 & US-01 a US-10 (transversal) & Habilitadora & T12 & Review UX/UI consistency & Verificación WCAG y coherencia con Figma. & 3 & Pablo Martinez & \textbf{Done} \\ \hline
1 & Sprint Goal & Habilitadora & T13 & Review Sprint docs & Actualización del reporte en Markdown. & 2 & Kirk Quiliano & \textbf{Done} \\ \hline
1 & US-01 a US-10 (transversal) & Habilitadora & T14 & Integrate Landing & Resolución de conflictos de merge en Git e integración de ramas. & 3 & Deiby Vargas & \textbf{Done} \\ \hline
1 & Sprint Goal & Habilitadora & T15 & Deploy Landing Page & Configuración de GitHub Pages y Actions. & 2 & Deiby Vargas & \textbf{Done} \\ \hline

\end{longtable}
\endgroup
\end{landscape}

#### 5.2.1.4. Development Evidence for Sprint Review

La siguiente matriz documenta la cadena completa de ejecución del Sprint con una fila por tarea: integrante, rama (GitFlow), commit y Pull Request, tarea, User Story y resultado.

**Ruta de trazabilidad:** Integrante $\rightarrow$ Branch $\rightarrow$ Commit / Pull Request $\rightarrow$ Task / US $\rightarrow$ Resultado.

\begin{landscape}
\begingroup
\small
\setlength{\tabcolsep}{4pt}
\begin{longtable}{|p{0.11\textwidth}|p{0.16\textwidth}|p{0.14\textwidth}|p{0.07\textwidth}|p{0.09\textwidth}|p{0.30\textwidth}|}
\caption{Matriz de trazabilidad del Sprint 1: integrante, rama, commit/PR, tarea, historia y resultado}\\
\hline
\textbf{Integrante} & \textbf{Branch (GitFlow)} & \textbf{Commit / PR} & \textbf{Task} & \textbf{US} & \textbf{Resultado} \\ \hline
\endfirsthead
\hline
\textbf{Integrante} & \textbf{Branch (GitFlow)} & \textbf{Commit / PR} & \textbf{Task} & \textbf{US} & \textbf{Resultado} \\ \hline
\endhead

Yazid Said & \texttt{develop} & PR \#6 / \texttt{91ffa24} & T01 & US-01 & Integración de componentes y propuesta de valor en la rama develop. \\ \hline
Yazid Said & \texttt{feature/footer} & PR \#5 / \texttt{abf9be7} & T08 & US-08 & Estructura del footer, enlaces informativos y cómo funciona. \\ \hline
Yazid Said & \texttt{chore/logo} & Commit \texttt{389e581} & T04 & US-04 & Adición del logotipo oficial y assets base del CTA institucional. \\ \hline
Pablo Martinez & \texttt{feat/navbar-hero} & PR \#1 / \texttt{db20de2} & T02 \newline T05 & US-02 \newline US-05 & Barra de navegación, Hero section y estructura base de seguridad y alertas. \\ \hline
Pablo Martinez & \texttt{feat/navbar-hero} & Commit \texttt{d55fc4a} & T07 \newline T12 & US-07 \newline - & Navegación a secciones de privacidad, consistencia UX/UI y accesibilidad. \\ \hline
Fernando Contreras & \texttt{feat/pricing} & Commit \texttt{baae70f} & T03 \newline T06 & US-03 \newline US-06 & Secciones institucionales, pricing tiers, testimonios y beneficios familiares. \\ \hline
Fernando Contreras & \texttt{feat/pricing} & Commit \texttt{bcbcc2d} & T11 & - & Ajustes CSS, testimonios y Media Queries para dispositivos móviles. \\ \hline
Kirk Quiliano & \texttt{docs/report} & Commit \texttt{15b22e8} & T09 \newline T13 & US-09 \newline - & Textos revisados en lenguaje accesible y actualización del repositorio del informe. \\ \hline
Deiby Vargas & \texttt{main} & PR \#32 / \texttt{f2d7652} & T14 \newline T15 & - & Orquestación de ramas, resolución de conflictos en Git y despliegue final. \\ \hline

\end{longtable}
\endgroup
\end{landscape}

Los Pull Requests y commits citados pueden verificarse en el repositorio de la organización. Los mensajes de commit siguen la convención Conventional Commits e incluyen trazabilidad directa hacia la funcionalidad implementada: **[GitHub-Url](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report)** (sección *Pull requests*, filtro *Merged*). Los mensajes de commit siguen la convención Conventional Commits e incluyen el identificador de la User Story cuando aplica.

#### 5.2.1.5. Execution Evidence for Sprint Review

La ejecución del Sprint fue validada mediante la revisión funcional de la Landing Page implementada.

Las principales funcionalidades verificadas fueron:

- Visualización correcta de la propuesta de valor de VitaLink.
- Presentación de beneficios para familiares y profesionales de salud.
- Visualización de la sección de alertas automáticas.
- Correcto funcionamiento en dispositivos móviles.
- Navegación entre las diferentes secciones.

Imagenes del landing page:

**Médicos**

- Inicio:

\includegraphics[width=0.7\linewidth]{assets/inicio.png}

- Descripción:

\includegraphics[width=0.7\linewidth]{assets/descripcion.png}

- Pagos:

\includegraphics[width=0.7\linewidth]{assets/pagos.png}

- Seguridad:

\includegraphics[width=0.7\linewidth]{assets/seguridada.png}

- Soporte:

\includegraphics[width=0.7\linewidth]{assets/soporte.png}


**Familiares**

- Inicio:

\includegraphics[width=0.7\linewidth]{assets/finciio.png}

- Descripción:

\includegraphics[width=0.7\linewidth]{assets/fdescripicion.png}

- Objetivos:

\includegraphics[width=0.7\linewidth]{assets/fobjetivos.png}

- Planes:

\includegraphics[width=0.7\linewidth]{assets/fplanes.png}

- Soporte:

\includegraphics[width=0.7\linewidth]{assets/fsoporte.png}




#### 5.2.1.6. Services Documentation Evidence for Sprint Review

Durante el Sprint 1 no se implementaron RESTful Web Services debido a que el alcance estuvo enfocado en la construcción inicial de la Landing Page.

La documentación de endpoints, Swagger/OpenAPI y pruebas mediante Postman será desarrollada en los siguientes Sprints cuando se implemente la capa backend de VitaLink.

#### 5.2.1.7. Software Deployment Evidence for Sprint Review


Durante el Sprint 1 se realizó el despliegue de la primera versión funcional de la Landing Page de VitaLink. El objetivo de esta actividad fue publicar el sitio web en un entorno accesible públicamente, permitiendo validar su funcionamiento fuera del entorno local de desarrollo.

Para el despliegue se utilizará **GitHub Pages**, aprovechando su integración directa con el repositorio de la Landing Page y su capacidad para publicar sitios web estáticos desarrollados con HTML, CSS y JavaScript.



\includegraphics[width=0.7\linewidth]{assets/softwaredeploy.png}


#### Proceso de despliegue

El proceso de despliegue de la Landing Page se realizará mediante los siguientes pasos:

1. Crear el repositorio correspondiente a la Landing Page de VitaLink dentro de GitHub.

2. Subir e integrar en la rama principal los archivos HTML, CSS, JavaScript y recursos estáticos necesarios para el funcionamiento del sitio.

3. Ingresar a la configuración del repositorio mediante la opción `Settings`.

4. Acceder a la sección `Pages` dentro de la configuración del repositorio.

5. Configurar el origen del despliegue seleccionando la rama `main` y la carpeta raíz `/`.

6. Guardar la configuración para iniciar el proceso de publicación mediante GitHub Pages.

7. Esperar a que GitHub complete el proceso de despliegue y genere la URL pública correspondiente.

8. Acceder a la URL generada y verificar que la Landing Page se visualice correctamente y que sus principales secciones funcionen según lo esperado.

#### 5.2.1.8. Team Collaboration Insights during Sprint

Durante el Sprint 1, el equipo trabajó de manera colaborativa utilizando GitHub como plataforma principal para el control de versiones y seguimiento de los aportes realizados durante el desarrollo de la Landing Page de VitaLink.

Cada integrante participó en las actividades asignadas mediante ramas independientes creadas a partir de la rama `develop`. Las funcionalidades desarrolladas fueron posteriormente integradas mediante Pull Requests, permitiendo revisar los cambios antes de incorporarlos al proyecto.

Los integrantes y sus respectivos usuarios de GitHub son:

| Team Member | GitHub Username |
|---|---|
| Fernando Contreras | FernSkibidi69 |
| Pablo Martinez | Delzekl |
| Yazid Said | BL4Z3K4D |
| Kirk Quiliano | Kirkcito |
| Deiby Vargas | poluxbinPe |

Durante el Sprint se utilizó una estrategia basada en GitFlow, manteniendo la rama `develop` como rama de integración y utilizando ramas `feature/*` para las funcionalidades desarrolladas.

Asimismo, los commits realizados durante la implementación siguieron la convención Conventional Commits, facilitando la identificación de cambios relacionados con nuevas funcionalidades, correcciones, documentación y estilos.

La colaboración del equipo será evidenciada mediante las estadísticas y registros disponibles en GitHub.

Link de commits del repositorio del reporte: <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/compare/main...develop>

Link de commits del repositorio del landing page: <https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/compare/main...develop>

Durante el desarrollo del proyecto VitaLink, todos los integrantes del equipo participaron activamente en las diferentes actividades correspondientes al ciclo de desarrollo del producto.

Las contribuciones del equipo no se limitan únicamente a los commits visibles en la sección de Contributors de GitHub, ya que algunos aportes fueron realizados mediante la organización de tareas, revisión de documentación, planificación de Sprints, diseño UX/UI, validación de entregables y coordinación del desarrollo.

Report:



![Commits del reporte](assets/commitrepor1.png){width=100%}
![Commits del reporte](assets/commitrepor3.png){width=100%}



Landing page:

\includegraphics[width=0.7\linewidth]{assets/commitlanding1.png}


\includegraphics[width=0.7\linewidth]{assets/commitrepor12.png}
### 5.2.2. Sprint 2

Durante el Sprint 2, el equipo se enfocó en desarrollar y desplegar la primera versión de la **Frontend Web Application de VitaLink utilizando Angular**.

El alcance estuvo orientado a implementar interfaces destinadas a profesionales de salud y familiares/adultos mayores, permitiendo visualizar alertas, identificar su nivel de urgencia, acceder al detalle de pacientes, visualizar información clínica y realizar acciones básicas ante una alerta.

Asimismo, durante este Sprint se continuó trabajando sobre la Landing Page desarrollada previamente y se realizó el despliegue público de la Frontend Web Application.

#### 5.2.2.1. Sprint Planning 2

| Sprint # | Sprint 2 |
|---|---|
| **Sprint Planning Background** | |
| **Date** | 2026-09-15 |
| **Time** | 7:00 PM |
| **Location** | Reunión virtual mediante Discord |
| **Prepared By** | Yazid Said |
| **Attendees (to planning meeting)** | Fernando Contreras, Pablo Martinez, Yazid Said, Kirk Quiliano, Deiby Vargas |
| **Sprint 1 Review Summary** | Durante el Sprint 1 se desarrolló la primera versión de la Landing Page de VitaLink, incluyendo las secciones asociadas a la épica EP-01 Captación y Confianza. Asimismo, se realizó su despliegue inicial y se estableció el flujo de trabajo mediante GitHub y Git Flow. |
| **Sprint 1 Retrospective Summary** | El equipo identificó la necesidad de mantener una distribución clara de tareas, realizar integraciones progresivas mediante Pull Requests y verificar continuamente la consistencia entre los diseños UX/UI y la implementación. Para el Sprint 2 se priorizará una mejor coordinación entre diseño, desarrollo e integración. |
| **Sprint Goal & User Stories** | |
| **Sprint 2 Goal** | Nuestro enfoque está en desarrollar y publicar la primera versión funcional de la Frontend Web Application de VitaLink. Creemos que esto permitirá que profesionales de salud, familiares y adultos mayores puedan visualizar información relevante sobre el estado de salud y las alertas de una manera simple y comprensible. Esto se confirmará cuando las principales interfaces correspondientes a las User Stories seleccionadas puedan ejecutarse correctamente desde la aplicación web desplegada. |
| **Capacidad planificada (compromiso, no velocidad completada)** | 19 Story Points |
| **Sum of Story Points** | 19 Story Points (US-11, US-12, US-13, US-18, US-19, US-20 y US-25: 3 + 2 + 2 + 2 + 3 + 2 + 5) |

#### 5.2.2.2. Aspect Leaders and Collaborators

Durante el Sprint 2 se identificaron los principales aspectos relacionados con el desarrollo de la primera versión de la Frontend Web Application.

Cada aspecto cuenta con un **Leader (L)**, responsable de orientar su desarrollo, y **Collaborators (C)**, quienes apoyarán las actividades correspondientes.

| Team Member | GitHub Username | Medical Frontend | Family Frontend | UX/UI & Accessibility | Sprint Documentation | Integration & Deployment |
|---|---|---|---|---|---|---|
| Fernando Contreras | FernSkibidi69 | C | L | C |  | C |
| Pablo Martinez | Delzekl | C | C | L | C |  |
| Yazid Said | BL4Z3K4D | L | C | C | C | C |
| Kirk Quiliano | Kirkcito |  | C |  | L | C |
| Deiby Vargas | poluxbinPe | C | C | C | C | L |

**L:** Leader  
**C:** Collaborator

La distribución planteada permitió relacionar los aspectos del Sprint con las tareas seleccionadas en el Sprint Backlog. Yazid Said lideró principalmente las interfaces dirigidas a profesionales de salud, Fernando Contreras las interfaces dirigidas a familiares y adultos mayores, Pablo Martinez la consistencia UX/UI y accesibilidad, Kirk Quiliano la documentación y Deiby Vargas la integración y despliegue.

#### 5.2.2.3. Sprint Backlog 2

Durante el Sprint 2, el equipo se enfocó en implementar las principales interfaces de la primera versión de la Frontend Web Application de VitaLink.

Las User Stories seleccionadas permitirán desarrollar vistas iniciales para profesionales de salud, familiares y adultos mayores. Para la gestión de las actividades se utilizará **Trello**, donde cada Work-item/Task será organizado de acuerdo con su estado de avance.

**Sprint Board:** Trello

[**URL del Sprint Board:**](https://trello.com/invite/b/6ac828aceaa0c53fc0e4235d/ATTI73a3e020cdfa31f843e5d02719051bfd102F8A9B/sprint-2)



 
![Tablero del Sprint Backlog 2](<assets/Sprint Backlog 2.png>){width=100%}




| Sprint # | Story Id | Story Title | Task Id | Task Title | Task Description | Estimation (Hours) | Assigned To | Status |
|---|---|---|---|---|---|---:|---|---|
| Sprint 2 | US-11 | Resumen inicial de alertas pendientes | T11 | Implement medical alert dashboard | Desarrollar el panel principal del médico mostrando la cantidad de alertas pendientes agrupadas según su nivel de urgencia. | 5 | Yazid Said | To-do |
| Sprint 2 | US-12 | Nivel de urgencia diferenciado | T12 | Implement urgency indicators | Implementar elementos visuales que permitan distinguir rápidamente el nivel de urgencia de cada alerta sin abrir su detalle. | 3 | Pablo Martinez | To-do |
| Sprint 2 | US-13 | Acceder al detalle de un paciente | T13 | Implement patient detail view | Desarrollar la vista que permita acceder al detalle del paciente directamente desde una alerta seleccionada. | 5 | Yazid Said | To-do |
| Sprint 2 | US-18 | Estado general al abrir la app | T14 | Implement family status dashboard | Desarrollar la pantalla principal para familiares y adultos mayores mostrando un indicador simple del estado general. | 5 | Fernando Contreras | To-do |
| Sprint 2 | US-19 | Recibir una alerta comprensible | T15 | Implement family alert view | Implementar una alerta que presente de forma clara qué ocurrió, su gravedad y el estado actual de atención. | 4 | Fernando Contreras | To-do |
| Sprint 2 | US-20 | Confirmar atención con una acción simple | T16 | Implement alert confirmation | Implementar una acción sencilla que permita confirmar la atención de una alerta y reflejar visualmente su nuevo estado. | 3 | Deiby Vargas | To-do |
| Sprint 2 | US-25 | Modo de uso extremadamente simple | T17 | Simplify primary interactions | Adaptar las principales interacciones de la aplicación para que puedan completarse utilizando un máximo de dos pasos. | 4 | Pablo Martinez | To-do |

**Compromiso planificado:** 19 Story Points. La velocidad efectivamente completada requiere contrastar el estado final de las siete historias con el tablero; los estados To-do de la tabla corresponden a la fotografía de planificación.

**Sum of Story Points:** 19 Story Points

**Total Estimated Hours:** 29 hours. Los identificadores T11 a T17 son locales al Sprint 2; coinciden numéricamente con T11 a T15 del Sprint 1 y no identifican las mismas tareas.

#### 5.2.2.4. Development Evidence for Sprint Review

Durante el Sprint 2 se implementó la primera versión funcional de la **Frontend Web Application de VitaLink utilizando Angular, TypeScript, HTML y CSS**.

El desarrollo fue organizado mediante ramas independientes e integración progresiva utilizando Pull Requests. Las funcionalidades implementadas abarcaron autenticación y control de roles, modelos y servicios asociados al cuidado del paciente, gestión del estado de la aplicación, interfaces de atención y componentes relacionados con pacientes y alertas.

**Repositorio de la Frontend Web Application:**

<https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend>

**Historial de commits:**

| Repository | Branch | Commit Id | Commit Message  | Committed on |
|---|---|---|---|---|
| vitalink-frontend | main | 7301ab42b3b14be1a0910009cf5eb0fad4cc04e1 | first commit | 07/10/2026 |
| vitalink-frontend | feature/base-shared | b18ed75a4618864607c8279aee40b67c966e6ae3 | chore(base): actualizar configuracion y traducciones.  | 07/10/2026 |
| vitalink-frontend | feature/auth-user-management | d2fc8b01a79bd6ecade92cb8d14b3546d95bce82| feat: implement user authentication, role guards and profile management| 08/10/2026 |
| vitalink-frontend | feature/patient-care-services | 1f747baf1b61b1c36c6b77444989ead57d87bd12 | feat: add patient care models, data mappers and care services| 08/10/2026 |
| vitalink-frontend | feature/care-workspace | 520e605cb790ddd86203d722a56507864f92d248 | feat: implement care workspace and patient care state management| 08/10/2026 |
| vitalink-frontend | feature/patient-alert-components | ec7a0249330bf3b721cb18dbf659cbf44fa279d7 | feature(upload)/patient-alert-components| 08/10/2026 |
| vitalink-frontend | main| a51b67c1d15cbf34c73d83d85e6c1c73675c4b20 | Merge pull request #5 from CodeBrokers-VitaLink/develop| 08/10/2026 |


#### 5.2.2.5. Execution Evidence for Sprint Review

Durante el Sprint 2 se validó la ejecución de las principales interfaces implementadas en la primera versión de la Frontend Web Application de VitaLink.

La aplicación permite diferenciar la experiencia según el rol del usuario, proporcionando interfaces específicas para profesionales de salud y familiares.

##### Vista para profesionales de salud

La interfaz médica permite visualizar el resumen de alertas y pacientes, diferenciar el nivel de prioridad de las alertas, aplicar filtros, consultar pacientes asignados y acceder al detalle e historial correspondiente.




\includegraphics[width=0.7\linewidth]{assets/vistaprofe.png}



##### Vista para familiares

La interfaz para familiares permite seleccionar al adulto mayor asociado, visualizar su estado general, consultar mediciones registradas, identificar alertas abiertas y acceder a información relacionada con su cuidado.


\includegraphics[width=0.7\linewidth]{assets/visatadefamilia.png}

**Página de login**

\includegraphics[width=0.7\linewidth]{assets/login.png}

**Dashboard de usuario y familiar/adulto mayor**

\includegraphics[width=0.7\linewidth]{assets/dashboard.png}

**Vista de familia/adulto mayor con alertas pendientes y nivel de urgencia diferenciado**

\includegraphics[width=0.7\linewidth]{assets/visatadefamilia.png}

**Vista del perfil del usuario familiar/adulto mayor**

\includegraphics[width=0.7\linewidth]{assets/vistadeperfil.png}

**Dashboard de usuario profesional de salud**

\includegraphics[width=0.7\linewidth]{assets/dashboardusuario.png}

**Vista de profesional de salud con alertas pendientes y nivel de urgencia diferenciado**

\includegraphics[width=0.7\linewidth]{assets/vistaprofe.png}

**Vista del perfil del usuario profesional de salud**





##### Gestión de alertas

La aplicación permite consultar información de las alertas, visualizar su estado y realizar acciones relacionadas con su atención según el rol correspondiente.


\includegraphics[width=0.7\linewidth]{assets/gestionalertas.png}






**Frontend Web Application desplegada:**

<https://vitalink-frontend-963x.onrender.com/>

#### 5.2.2.6. Services Documentation Evidence for Sprint Review

Durante el Sprint 2 no se implementaron todavía los **RESTful Web Services definitivos de VitaLink mediante Java y Spring Boot**.

El alcance del Sprint estuvo enfocado principalmente en la implementación y despliegue de la primera versión de la Frontend Web Application.

Para validar los diferentes flujos de la aplicación, el frontend consume una API de demostración configurada mediante `environment.apiUrl`. Esta API permite utilizar información temporal para representar pacientes, alertas, mediciones e intervenciones.

#### 5.2.2.7. Software Deployment Evidence for Sprint Review

Durante el Sprint 2 se realizó el despliegue de la primera versión funcional de la Frontend Web Application de VitaLink, permitiendo acceder públicamente a las interfaces desarrolladas durante el Sprint.

##### Landing Page

La Landing Page continúa disponible públicamente mediante GitHub Pages.

**Repositorio:**

<https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page>

**URL desplegada:**

<https://codebrokers-vitalink.github.io/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/>

![Vitalink_landing.png](assets/Vitalink_landing.png)

##### Frontend Web Application

La primera versión de la Frontend Web Application fue desarrollada utilizando Angular y desplegada mediante **Vercel**.

El proceso general de despliegue comprendió:

1. Desarrollo de funcionalidades mediante ramas independientes.
2. Integración y revisión de cambios mediante Pull Requests.
3. Integración de las funcionalidades desarrolladas.
4. Generación de la versión de producción de la aplicación Angular.
5. Despliegue de la aplicación mediante Vercel.
6. Validación del funcionamiento desde la URL pública.

**Repositorio de Frontend Web Application:**

<https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend>

**URL desplegada:**

<https://vitalink-frontend-963x.onrender.com/>

##### Evidencias


\includegraphics[width=0.7\linewidth]{assets/evidenciareport.png}



\includegraphics[width=0.7\linewidth]{assets/urldesplega.png}



\includegraphics[width=0.7\linewidth]{assets/evidenciainciosesion.png}


#### 5.2.2.8. Team Collaboration Insights during Sprint

Durante el Sprint 2, los integrantes colaborarán en el desarrollo de la primera versión de la Frontend Web Application utilizando GitHub como plataforma de control de versiones y colaboración.

Los integrantes y sus usuarios de GitHub son:

| Team Member | GitHub Username |
|---|---|
| Fernando Contreras | FernSkibidi69 |
| Pablo Martinez | Delzekl |
| Yazid Said | BL4Z3K4D |
| Kirk Quiliano | Kirkcito |
| Deiby Vargas | poluxbinPe |

Las funcionalidades serán implementadas mediante ramas feature y posteriormente integradas hacia `develop` mediante Pull Requests.

##### Evidencia de contribuciones del Sprint 2

Durante el Sprint 2, el equipo CodeBrokers desarrolló la primera versión de la Frontend Web Application de VitaLink utilizando Angular, TypeScript, HTML y CSS. La organización del trabajo comprendió las interfaces médicas y familiares, la consistencia visual, la documentación del Sprint y la integración y publicación de la aplicación.

La siguiente relación se basa en las responsabilidades registradas en Aspect Leaders and Collaborators, las tareas del Sprint Backlog y las evidencias de ejecución. Las capturas permiten observar resultados del equipo; la atribución individual debe complementarse con los Pull Requests o commits correspondientes.

##### Fernando Contreras — Frontend familiar

Fernando figuró como responsable principal del frontend dirigido a familiares y adultos mayores. El Sprint Backlog le asignó las tareas T14 y T15, relacionadas con la presentación del estado general del adulto mayor y la visualización comprensible de sus alertas.

Estas tareas abordaron la necesidad de facilitar la consulta de información de salud sin exigir la interpretación de valores técnicos aislados. Las capturas muestran un panel familiar con selección del adulto mayor, indicador de estado general, mediciones y cantidad de alertas abiertas.

La evidencia visual respalda la existencia de estas interfaces. El envío de notificaciones permanece pendiente y no forma parte del resultado acreditado para este Sprint.

##### Pablo Martinez — Consistencia visual e interacción

Pablo figuró como responsable principal de UX/UI y accesibilidad. Se le asignaron las tareas T12 y T17, orientadas a diferenciar visualmente la urgencia de las alertas y simplificar las interacciones principales.

Estas responsabilidades abordaron la necesidad de reconocer prioridades y consultar información mediante una interfaz comprensible. Las capturas muestran etiquetas de prioridad, diferencias de color, tarjetas informativas y controles de navegación.

La evidencia presentada permite observar estos elementos visuales. La comprobación del máximo de dos pasos y del cumplimiento de criterios de accesibilidad requiere registrar los recorridos y las verificaciones correspondientes.

##### Yazid Said — Frontend médico

Yazid figuró como responsable principal de las interfaces para profesionales de salud y como preparador del Sprint Planning 2. El Sprint Backlog le asignó las tareas T11 y T13, correspondientes al panel médico de alertas y al acceso al detalle del paciente.

Estas tareas abordaron la necesidad de organizar la información de pacientes y facilitar la identificación de casos que requieren atención. Las capturas muestran indicadores de alertas pendientes y en revisión, pacientes asignados, mediciones e indicadores de prioridad.

También se observan accesos al historial y detalle del paciente. La demostración del recorrido desde una alerta hasta el paciente asociado debe complementar la evidencia visual.

##### Kirk Quiliano — Documentación del Sprint

Kirk figuró como responsable principal de la documentación del Sprint 2 y como colaborador en el frontend familiar y en la integración.

El informe reúne la planificación, la distribución de responsabilidades, el backlog, el historial de commits y las evidencias de ejecución y despliegue. Estos apartados constituyen el resultado documental del Sprint y permiten describir el alcance de la versión desarrollada.

Para sustentar su aporte individual, corresponde relacionar las actualizaciones del reporte con los commits o Pull Requests de documentación. La responsabilidad asignada identifica su ámbito de participación, pero no permite atribuirle por sí sola cada modificación del informe.

##### Deiby Vargas — Integración y despliegue

Deiby figuró como responsable principal de integración y despliegue. Además, el Sprint Backlog le asignó la tarea T16, relacionada con la confirmación de atención de alertas.

La integración y publicación abordaron la necesidad de reunir los componentes desarrollados en una versión accesible para su demostración. El informe registra la integración mediante Pull Requests y la publicación de la aplicación en Vercel.

Respecto a T16, la evidencia disponible muestra la consulta de estados y accesos al seguimiento de alertas, pero no documenta por completo la confirmación de atención. Aunque el equipo confirmó que los cambios se conservan al recargar la página, este comportamiento debe demostrarse específicamente para dicha acción. La notificación al resto de la red de cuidado permanece pendiente.

##### Resultados y alcance del trabajo colaborativo

El resultado conjunto del Sprint fue una aplicación web publicada con interfaces diferenciadas para profesionales de salud y familiares, consulta de pacientes y mediciones, e identificación visual de alertas y prioridades.

La versión utiliza datos de demostración. El equipo confirmó que los cambios se conservan al recargar la página; sin embargo, el envío de notificaciones y la integración con los servicios definitivos corresponden a entregas posteriores.

Para completar la trazabilidad individual, cada aporte debe vincularse con la tarea correspondiente y con un commit o Pull Request que permita comprobar su ejecución. Las responsabilidades asignadas, las evidencias visuales y los cambios del repositorio deben describir un mismo resultado.


Las evidencias de colaboración correspondientes al Sprint 2 incluirán:



\includegraphics[width=0.7\linewidth]{assets/evidenciareport.png}



\includegraphics[width=0.7\linewidth]{assets/urldesplega.png}



\includegraphics[width=0.7\linewidth]{assets/evidenciainciosesion.png}


Estas evidencias permitirán identificar los aportes realizados por cada integrante y mantener trazabilidad sobre el trabajo colaborativo desarrollado durante el Sprint 2.

### 5.2.3. Sprint 3

El Product Backlog de la sección 3.3 es la línea base para identificar historias y Story Points. La documentación de Sprint 2 registra siete historias de interfaz y un compromiso de 19 SP; sus evidencias muestran vistas de la aplicación y una API de demostración, pero no acreditan por sí solas la aceptación final de cada historia. Los repositorios de frontend y backend contienen trabajo posterior de integración, por lo que se separa aquí el contexto técnico observable del compromiso del Sprint 3. La ficha de 5.2.3.1 registra los acuerdos de planificación confirmados por el coordinador del equipo. El cierre de las historias se presenta por separado en 5.2.3.3, con la misma fuente declarada.

#### 5.2.3.1. Sprint Planning 3

La siguiente ficha registra la planificación del Sprint 3 a partir de la confirmación de Yazid Said Conde, responsable de coordinar la reunión y registrar los acuerdos. Distingue el compromiso acordado al planificar del resultado comunicado al cierre. Los repositorios y PR de 5.2.3.4 complementan la trazabilidad técnica.

![Representación ilustrativa de los integrantes de CodeBrokers para Sprint Planning 3.](assets/reunion-1.png){width=90%}

La imagen representa a los cinco integrantes del grupo; no es una captura de la reunión ni acredita su asistencia.

| Sprint # | Sprint 3 |
|---|---|
| **Sprint Planning Background** | El Sprint 2 documentó interfaces Angular para profesionales y familiares y consumo de una API de demostración. El repositorio posterior del backend documenta módulos IAM, Providers y Care con persistencia JPA; el frontend posterior declara flujos integrados. Estas fuentes describen evolución técnica, no el compromiso acordado en el planning. |
| **Date / Time / Location** | 12/11/2026, 8:00 p. m.. Reunión virtual mediante Microsoft Teams. |
| **Prepared By** | Yazid Said Conde (BL4Z3K4D), responsable de coordinar la reunión y registrar sus acuerdos. |
| **Attendees (to planning meeting)** | Fernando Fabrizio Contreras Panuera; Pablo Martinez Gaona; Kirk Douglas Quiliano Motta; Yazid Said Conde; Deiby Juan Vargas Manchinelli. Participó todo el equipo, según confirmación del coordinador. |
| **Sprint 2 Review Summary** | El Report aporta capturas de paneles médico y familiar, alertas y URL del frontend desplegado en Vercel. Su sección 5.2.2.6 identifica una API de demostración; no hay en esa revisión evidencia de servicios REST definitivos. La aceptación final de las siete historias sigue pendiente de cotejo con el tablero. |
| **Sprint 2 Retrospective Summary** | Los acuerdos específicos de la retrospectiva del Sprint 2 no fueron proporcionados para esta actualización; no se reconstruyen a partir de los PR. |
| **Sprint 3 Goal** | Integrar la consulta y atención de alertas entre el frontend y el backend, permitiendo registrar observaciones y controlar el acceso según el rol y la relación con el paciente. |
| **Sprint Goal & User Stories** | TS-02, TS-04, TS-05 y TS-11, aprobadas según confirmación del equipo. Véase la sección 3.1 para los criterios y 3.3 para sus estimaciones. La aprobación del alcance no implica aceptación de las historias como terminadas. |
| **Sprint 3 Velocity** | Alcance planificado: 13 SP. Resultado comunicado al cierre: 13 SP completados de 13 SP comprometidos, según el coordinador. Esta cifra corresponde al Sprint 3 y no es un promedio de velocidad histórica. |
| **Sum of Story Points** | 13 SP correspondientes a las cuatro historias aprobadas: TS-02 (3), TS-04 (3), TS-05 (2) y TS-11 (5), según la línea base de 3.3. |
| **Fuente de los acuerdos** | Confirmación directa de Yazid Said Conde, coordinador e integrante de CodeBrokers, para la actualización del informe. Los datos de la reunión del 12/11/2026 proceden de su declaración; no se conserva una grabación de esa sesión. |
| **Registros fechados del reparto** | Chat del equipo, 02/11/2026, 4:24 p. m.: el coordinador distribuye el backend en partes por integrante, fija el orden de integración y pide crear cada rama desde `develop`. Chat del equipo, 03/11/2026, 3:42 p. m.: se publica la repartición de las secciones del informe del Sprint 3 en cinco bloques, con encuesta de elección. Ambos mensajes son anteriores a los PR del Sprint 3 y se identifican en la sección 5.2.3.8. |

**Acuerdos de planificación y seguimiento**

1. Trabajar TS-02, TS-04, TS-05 y TS-11 como alcance comprometido del Sprint 3, con un total de 13 SP.
2. Orientar el trabajo al listado de alertas, la transición de estados, el registro de observaciones y el control de acceso a los datos de salud.
3. Mantener la coordinación de la reunión y el registro de acuerdos en Yazid Said Conde, con participación del equipo de backend y frontend en la verificación del cumplimiento de las historias.

Yazid Said Conde, coordinador de la verificación conjunta del equipo, confirmó que se terminaron las cuatro historias comprometidas. El cierre comunicado por el equipo y su trazabilidad técnica se registran en 5.2.3.3. La confirmación del responsable se distingue de los resultados de pruebas reproducibles adjuntos al informe.

Los criterios actuales de TS-11 en 3.1 describen sesiones bearer opacas y acceso por rol y vínculo con el paciente: HTTP 401 sin sesión válida y HTTP 404 al consultar un paciente ajeno. Estos criterios permiten contrastar el resultado comunicado con la evidencia técnica y de pruebas.

#### 5.2.3.2. Aspect Leaders and Collaborators

El trabajo técnico del Sprint 3 se concentró en **backend y frontend**, según la aclaración del coordinador. La colaboración se registra a nivel de equipo en estas dos áreas.

**Distribución ejecutada.** La tabla registra el aspecto que cada integrante lideró o en el que colaboró. Se obtiene del reparto del 02/11/2026 y del autor de cada Pull Request y commit en los repositorios; la relación completa de ramas y PR está en 5.2.3.8.

| Team Member | GitHub Username | Base e integración del backend | IAM (TS-11) | Care: alertas y observaciones (TS-02, TS-04, TS-05) | Providers y registro | Frontend integrado | Despliegue | Documentación del Sprint |
|---|---|---|---|---|---|---|---|---|
| Yazid Said Conde | BL4Z3K4D | L | C |  | C | L | L | C |
| Deiby Juan Vargas Manchinelli | poluxbinPe | C | L |  |  |  |  | C |
| Pablo Martinez Gaona | de123kl / Delzekl | C |  | L |  |  |  | C |
| Fernando Fabrizio Contreras Panuera | FernSkibidi69 | C |  |  | L |  |  | C |
| Kirk Douglas Quiliano Motta | Kirkcito | C |  |  | C |  |  | L |

**L:** Leader · **C:** Collaborator

Yazid creó la base del backend (PR #1), integró cada parte en `develop` y desplegó el frontend y el backend en Render con TiDB. Deiby aportó IAM (PR #3), Pablo el contexto Care (PR #4), Fernando Providers (PR #5) y Kirk el módulo de registro familiar, integrado en el PR #6. Cada integrante documentó en el informe el bloque que eligió en la repartición del 03/11/2026.

**Equipo de trabajo:** Fernando Fabrizio Contreras Panuera, Pablo Martinez Gaona, Kirk Douglas Quiliano Motta, Yazid Said Conde y Deiby Juan Vargas Manchinelli.

**Coordinación de la reunión y acuerdos:** Yazid Said Conde (BL4Z3K4D). **Verificación del cumplimiento:** participación conjunta de los cinco integrantes, con coordinación de Yazid. Los cinco integrantes participaron en la reunión de planificación mediante Microsoft Teams, según la confirmación del coordinador registrada en 5.2.3.1.

#### 5.2.3.3. Sprint Backlog 3

**Alcance y cierre comunicado:** el equipo comprometió TS-02, TS-04, TS-05 y TS-11 (13 SP). Yazid Said Conde confirmó que las cuatro historias fueron terminadas. La siguiente tabla registra ese resultado por historia, según la declaración del coordinador.

| Story Id | Historia comprometida | SP | Estado comunicado | Equipo de verificación |
|---|---|---:|---|---|
| TS-02 | Listado de alertas | 3 | Terminada | Fernando Contreras, Pablo Martinez, Kirk Quiliano, Yazid Said y Deiby Vargas |
| TS-04 | Transición de estado de una alerta | 3 | Terminada | Fernando Contreras, Pablo Martinez, Kirk Quiliano, Yazid Said y Deiby Vargas |
| TS-05 | Observaciones sobre una alerta | 2 | Terminada | Fernando Contreras, Pablo Martinez, Kirk Quiliano, Yazid Said y Deiby Vargas |
| TS-11 | Control de acceso a datos de salud (RBAC) | 5 | Terminada | Fernando Contreras, Pablo Martinez, Kirk Quiliano, Yazid Said y Deiby Vargas |
| **Total** | **4 de 4 historias comprometidas** | **13** | **Terminadas, según confirmación del coordinador.** | **Fernando Contreras, Pablo Martinez, Kirk Quiliano, Yazid Said y Deiby Vargas** |

**Integrantes del equipo de verificación:** Fernando Fabrizio Contreras Panuera, Pablo Martinez Gaona, Kirk Douglas Quiliano Motta, Yazid Said Conde y Deiby Juan Vargas Manchinelli. Yazid coordina el seguimiento y comunica el cierre; la responsabilidad de revisión se comparte con el equipo de backend y frontend, conforme a la aclaración del coordinador.

La participación por áreas se describe en 5.2.3.2 y los aportes de implementación se relacionan con los PR y commits de 5.2.3.4. Esa evidencia fundamenta el contexto técnico de la revisión conjunta, sin atribuir a cada autor la ejecución de pruebas que no estén documentadas.

**Trazabilidad documental del cierre**

| Historia | Evidencia técnica escrita en 5.2.3.4 | Relación con el alcance |
|---|---|---|
| TS-02 | Backend PR #4, commit `ef9c516`; Frontend PR #6, commit `6be0699`. | Módulo Care y conexión del frontend con los servicios de consulta. |
| TS-04 | Backend PR #4, commit `ef9c516`. | Gestión de alertas e intervenciones; contrato de cambio de estado descrito en 5.2.3.6. |
| TS-05 | Backend PR #4, commit `ef9c516`. | Registro de observaciones e historial de intervenciones descritos en 5.2.3.6. |
| TS-11 | Backend PR #3, commits `1505a3d` y `b0d0d7b`; PR #4 para el contexto Care. | Sesiones bearer, seguridad y acceso a registros de cuidado. |

**Fuente del estado:** confirmación directa de Yazid Said Conde como coordinador de la verificación compartida con el equipo para las cuatro historias. Los PR y commits aportan evidencia de implementación; sus descripciones no sustituyen los resultados de cada escenario de aceptación.

**Tareas ejecutadas.** Cada tarea corresponde a un Pull Request o a un grupo de commits identificable en GitHub. La estimación en horas es una referencia registrada al documentar el cierre del Sprint según el alcance de cada PR; no es una medición del tiempo invertido. El estado y la fecha provienen del merge en `develop`.

```{=latex}
\begin{landscape}
\footnotesize
```

| Sprint # | Story Id | Story Title | Task Id | Task Title | Task Description | Estimation (Hours) | Assigned To | Status |
|---|---|---|---|---|---|---:|---|---|
| Sprint 3 | TS-11 | Control de acceso a datos de salud (RBAC) | S3-T01 | Base del backend | Proyecto Spring Boot con la estructura por bounded contexts y la configuración compartida (Backend PR #1). | 4 | Yazid Said | Done (02/11) |
| Sprint 3 | TS-11 | Control de acceso a datos de salud (RBAC) | S3-T02 | IAM: usuarios, sesiones y seguridad | Modelo de usuario y sesión, repositorios, servicios, token bearer y endpoints de autenticación (Backend PR #3). | 8 | Deiby Vargas | Done (03/11) |
| Sprint 3 | TS-02, TS-04, TS-05 | Listado, transición y observaciones de alertas | S3-T03 | Contexto Care | Pacientes, mediciones, alertas con versión, transiciones e intervenciones con nota (Backend PR #4). | 10 | Pablo Martinez | Done (03/11) |
| Sprint 3 | TS-11 | Control de acceso a datos de salud (RBAC) | S3-T04 | Providers: clínicas y médicos | Consulta de clínicas y médicos usada en el registro y en el vínculo con el paciente (Backend PR #5). | 5 | Fernando Contreras | Done (04/11) |
| Sprint 3 | TS-11 | Control de acceso a datos de salud (RBAC) | S3-T05 | Registro familiar | Alta de la cuenta familiar con su paciente y médico asignado (commit `de1d76d`, Backend PR #6). | 5 | Kirk Quiliano | Done (04/11) |
| Sprint 3 | TS-02 | Listado de alertas | S3-T06 | Integración del frontend con el backend | Registro, inicio de sesión y seguimiento de alertas consumiendo la API (Frontend PR #6). | 8 | Yazid Said | Done (04/11) |
| Sprint 3 | TS-02, TS-11 | Listado de alertas; RBAC | S3-T07 | Despliegue en Render y TiDB | Publicación del backend y del frontend con la base de datos en TiDB Cloud (commits `ada664f` y `ccc914f`). | 4 | Yazid Said | Done (08/11) |
| Sprint 3 | TS-02 | Listado de alertas | S3-T08 | Catálogos y validación de mediciones | Catálogo de clínicas, rangos de medición y colores por severidad (commits del 09/11 y 10/11 en ambos repositorios). | 5 | Yazid Said | Done (10/11) |

```{=latex}
\normalsize
\end{landscape}
```

**Total estimado:** 49 horas en ocho tareas. Las historias TS-02, TS-04, TS-05 y TS-11 (13 SP) se apoyan en las tareas S3-T01 a S3-T08.

**Trazabilidad para el refinamiento:** [Product Backlog y SP](../30-chapter-three/33-product-backlog.md), [criterios de las historias](../30-chapter-three/31-user-stories.md), [PR de IAM del backend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/3), [PR de integración de registro del frontend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/6), [README del backend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/blob/main/README.md) y [README del frontend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/blob/main/README.md).

**Sprint Board 3:** el Sprint 3 no usó un tablero de Trello independiente. El seguimiento de las tareas se hizo con las ramas y los Pull Requests de cada repositorio. La lista de PR del backend se muestra en 5.2.3.8. Los enlaces de Trello del Product Backlog y del Sprint 1 se encuentran en 3.3 y 5.2.1.3.

#### 5.2.3.4. Development Evidence for Sprint Review

Durante el Sprint 3 se construyó la primera versión de los **RESTful Web Services de VitaLink con Java, Spring Boot, Spring Data JPA y Spring Security**, y se integró la Frontend Web Application con esos servicios. El backend se organizó como un monolito modular con cuatro bounded contexts:

- **IAM:** registro, inicio y cierre de sesión, consulta de usuarios y seguridad con contraseñas cifradas con BCrypt y tokens bearer opacos.
- **Care:** pacientes, mediciones, alertas, intervenciones, cuidadores y relaciones de cuidado.
- **Providers:** clínicas y médicos.
- **Enrollment:** registro de una familia junto con su paciente.

El código se integró con GitFlow: cada integrante trabajó en una rama `feature/*` creada desde `develop`, la integró mediante Pull Request y `develop` se publicó en `main` con un Pull Request final. Después de la integración se hicieron mejoras en ramas `improvement/*`:

- validación de rangos de los signos vitales;
- catálogo de rangos de referencia de las mediciones;
- selección de clínica durante el registro;
- colores del estado de los pacientes según la severidad de sus mediciones.

Además, se configuró el despliegue en Render y TiDB Cloud y se actualizaron los enlaces de la Landing Page hacia el frontend desplegado.

**Repositorios:**

- Backend (Web Services): https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend
- Frontend Web Application: https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend
- Landing Page: https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page

**Commits utilizados como antecedentes técnicos del Sprint 3:**

La tabla muestra los commits de implementación de los tres repositorios en el orden en que se hicieron. No incluye los commits de *merge*, que aparecen en la tabla de Pull Requests. Los commits citados no tienen cuerpo de mensaje; por eso esa columna aparece con un guion. La reunión se registra el 12/11/2026 a las 8:00 p. m.; los cambios fechados antes de esa reunión se presentan como antecedentes técnicos disponibles y conservan sus fechas originales. No se atribuye su creación a acuerdos posteriores.

```{=latex}
\begin{landscape}
\footnotesize
```

| Repository | Branch | Commit Id | Commit Message | Commit Message Body | Committed on (Date) |
|---|---|---|---|---|---|
| CodeBrokers-Landin_Page | feature/vitalink.responsive | 8d7d97a | fix: mejorar responsive y navegación de la landing VitaLink | — | 26/10/2026 |
| CodeBrokers-Landin_Page | feature/vitalink.responsive | 6feb4c9 | fix: dirigir todos los CTA a la aplicación frontend | — | 26/10/2026 |
| CodeBrokers-Landin_Page | feature/vitalink.responsive | 8240813 | chore: eliminar comentarios del código de la landing | — | 26/10/2026 |
| CodeBrokers-Landin_Page | feature/vitalink.responsive | 4bd2b1f | feature/ fix the coments | — | 26/10/2026 |
| CodeBrokers-Backend | main | 691d3d2 | chore: crear proyecto base Spring Boot con Java y Lombok | — | 02/11/2026 |
| CodeBrokers-Backend | feature/arquitectura-de-carpetas-base | 119f3f1 | chore: agregar configuracion y componentes compartidos | — | 02/11/2026 |
| CodeBrokers-Backend | feature/arquitectura-de-carpetas-base | 468fe66 | docs: simplificar instrucciones del README | — | 02/11/2026 |
| CodeBrokers-Backend | feature/iam-authentication | 8bfd566 | feat(iam): add user and session domain model | — | 02/11/2026 |
| CodeBrokers-Backend | feature/iam-authentication | 169f003 | feat(iam): add user and session repositories | — | 02/11/2026 |
| CodeBrokers-Backend | feature/iam-authentication | ae1e520 | feat(iam): add authentication and user query services | — | 02/11/2026 |
| CodeBrokers-Backend | feature/iam-authentication | 1505a3d | feat(iam): add bearer token security configuration | — | 02/11/2026 |
| CodeBrokers-Backend | feature/iam-authentication | b0d0d7b | feat(iam): add authentication REST endpoints | — | 02/11/2026 |
| CodeBrokers-Backend | feature/clinic-care | ef9c516 | feat: add clinic care bounded context | — | 03/11/2026 |
| CodeBrokers-Backend | feature/providers | a2932f7 | feat(providers): add clinics and doctors module | — | 04/11/2026 |
| CodeBrokers-Backend | feature/registro-familiar | de1d76d | feat: agregar modulo registro familiar | — | 04/11/2026 |
| CodeBrokers-Backend | feature/registro-familiar | 0568c7f | fix(docker): corregir nombre del proyecto a vitalink | — | 04/11/2026 |
| CodeBrokers-Backend | feature/registro-familiar | b2e2327 | refactor: simplify family registration | — | 04/11/2026 |
| CodeBrokers-Frontend | feature/register-integration | 6be0699 | Integra registro y seguimiento con el backend de VitaLink | — | 04/11/2026 |
| CodeBrokers-Backend | main | ada664f | Configure deployment for Render and TiDB | — | 08/11/2026 |
| CodeBrokers-Frontend | main | ccc914f | Configure frontend deployment and production API | — | 08/11/2026 |
| CodeBrokers-Backend | improvement/clinic-catalog | e8bd635 | Ensure clinic catalog is available for registration | — | 09/11/2026 |
| CodeBrokers-Frontend | improvement/clinic-registration | b1d0998 | Improve clinic selection during account registration | — | 09/11/2026 |
| CodeBrokers-Backend | improvement/vital-sign-validation | ef947f4 | Validate supported ranges for initial vital measurements | — | 10/11/2026 |
| CodeBrokers-Backend | improvement/measurement-status-catalog | 3bb8f77 | Initialize production measurement reference catalog | — | 10/11/2026 |
| CodeBrokers-Frontend | improvement/vital-sign-guidance | 596530e | Add per-field guidance and limits for vital measurements | — | 10/11/2026 |
| CodeBrokers-Frontend | improvement/patient-status-colors | 098e3e3 | Color patient summaries using measurement severity | — | 10/11/2026 |
| CodeBrokers-Landin_Page | main | 2c8bd78 | fix: point CTA buttons to Render frontend | — | 11/11/2026 |
| CodeBrokers-Landin_Page | main | 01adf18 | fix: refresh cached script for Render CTA links | — | 11/11/2026 |

```{=latex}
\normalsize
\end{landscape}
```

**Pull Requests utilizados para la trazabilidad técnica del Sprint 3:**

| Repository | Pull Request | Branch (origen → destino) | Autor (GitHub) | Merged on | Contenido |
|---|---|---|---|---|---|
| CodeBrokers-Landin_Page | #8 y #10 | feature/vitalink.responsive → develop | BL4Z3K4D | 26/10/2026 | Diseño responsive, navegación y enlaces CTA hacia el frontend. |
| CodeBrokers-Landin_Page | #9 y #11 | develop → main | BL4Z3K4D | 26/10/2026 | Publicación de la Landing Page actualizada. |
| CodeBrokers-Backend | #1 | feature/arquitectura-de-carpetas-base → develop | BL4Z3K4D | 02/11/2026 | Proyecto base, configuración, componentes compartidos y OpenAPI. |
| CodeBrokers-Backend | #3 | feature/iam-authentication → develop | poluxbinPe | 03/11/2026 | Bounded context IAM: usuarios, sesiones, seguridad y endpoints de autenticación. |
| CodeBrokers-Backend | #4 | feature/clinic-care → develop | de123kl | 03/11/2026 | Bounded context Care: pacientes, mediciones, alertas e intervenciones. |
| CodeBrokers-Backend | #5 | feature/providers → develop | FernSkibidi69 | 04/11/2026 | Bounded context Providers: clínicas y médicos. |
| CodeBrokers-Backend | #6 | feature/registro-familiar → develop | BL4Z3K4D | 04/11/2026 | Bounded context Enrollment: registro de la familia con su paciente. |
| CodeBrokers-Backend | #7 | develop → main | BL4Z3K4D | 04/11/2026 | Primera versión integrada de los Web Services. |
| CodeBrokers-Frontend | #6 | feature/register-integration → develop | BL4Z3K4D | 04/11/2026 | Integración del registro y del seguimiento con el backend. |
| CodeBrokers-Frontend | #7 | develop → main | BL4Z3K4D | 04/11/2026 | Publicación de la integración con los Web Services. |

Las ramas `improvement/*` se integraron a `develop` y luego a `main` con *merges* locales, sin Pull Request; esos *merges* pueden verse en el historial de cada repositorio. Todos los commits y Pull Requests citados pueden verificarse en las secciones *Commits* y *Pull requests* (filtro *Closed*) de cada repositorio.

#### 5.2.3.5. Execution Evidence for Sprint Review
Durante el Sprint 3, el equipo avanzó en la integración de la Frontend Web Application de VitaLink con los servicios RESTful desarrollados mediante Java y Spring Boot.

La solución contempla funcionalidades de autenticación, registro de usuarios, consulta de pacientes, visualización de mediciones y gestión de alertas. Las evidencias siguientes complementan el registro histórico del Sprint 3 con una comprobación del despliegue aportada por Yazid Said Conde el 28/11/2026. La recarga fue realizada y confirmada por el usuario; la revisión documental relaciona las capturas de la interfaz y las respuestas de la API.

##### 5.2.3.5.1. Paneles por rol y consumo del backend

**Entorno de referencia:** frontend publicado en Render y backend RESTful de VitaLink. Las capturas muestran un panel de cuidado profesional y un panel de cuidado familiar asociados al mismo paciente de prueba. No documentan el formulario de inicio de sesión ni una prueba de denegación de acceso entre roles.

| Caso | Comprobación | Resultado documentado | Evidencias |
|---|---|---|---|
| FE-01 | Identificar las vistas profesional y familiar. | Ambos paneles muestran a Maruja Sanchez con el mismo identificador de paciente. | E-01 y E-02. |
| FE-02 | Consultar mediciones desde el backend desplegado. | Network muestra GET /api/v1/records y HTTP 200; el JSON contiene una glucosa de 64 mg/dL, coincidente con el panel profesional. El origen registrado es simulation. | E-01, E-03 y E-04. |
| FE-03 | Relacionar una observación médica entre API y panel familiar. | Coinciden el paciente, la profesional Valeria Mendoza Castro y el texto «Tomar agua». | E-05, E-06 y E-07. |
| FE-04 | Volver a consultar la observación después de recargar. | Según confirmación de Yazid, E-06 y E-07 se tomaron tras recargar. Se conserva el mismo ID de observación, texto y fecha de atención de E-05. | E-05 a E-07. |

**Datos usados para relacionar las capturas**

- Paciente: `P-7ef3e990-dae2-40cd-be31-ce5c380e73b7`.
- Observación: `a2941995-c424-4b69-915f-d508dfe0bc18`.
- Texto: «Tomar agua»; profesional: Valeria Mendoza Castro.
- Atención: `2026-11-28T21:37:27.879742Z`, correspondiente a las 4:37 p. m. de Lima que muestra la interfaz.

La medición de glucosa tiene origen `simulation` y una nota de simulación inicial ingresada por el familiar; no se presenta como dato capturado por un dispositivo médico real.

##### 5.2.3.5.2. Secuencia para reproducir la consulta y persistencia

1. Acceder con cuentas de prueba de profesional y familiar vinculadas al mismo paciente y abrir sus respectivos paneles.
2. Abrir Network, recargar y seleccionar `records`. Comprobar en Headers el método GET, la URL del backend y HTTP 200. Relacionar el JSON de Response con el ID del paciente y sus mediciones visibles.
3. Registrar una observación desde la cuenta profesional y consultar `observations` desde el panel familiar. Identificar su ID, autor, texto y fecha de atención.
4. Recargar el panel familiar, seleccionar la nueva respuesta de `observations` y comparar los mismos campos. Comprobar también que el texto y la atención siguen visibles en la interfaz.

**Resultado y alcance:** las capturas respaldan el consumo de la API y la visualización de una observación médica entre las vistas, con conservación tras recarga confirmada por el usuario. No incluyen el request de creación o actualización, una transición de estados de una alerta identificada ni el recorrido de autenticación. Esos escenarios se distinguen de la comprobación de observaciones aquí documentada.

##### 5.2.3.5.3. Capturas de la comprobación

```{=latex}
\clearpage
```

**E-01. Panel profesional con paciente y mediciones.**

```{=latex}
\begin{center}
\includegraphics[width=\linewidth,height=0.72\textheight,keepaspectratio]{assets/frontend-doctor-panel.png}
\end{center}
```

```{=latex}
\clearpage
```

**E-02. Panel familiar antes de visualizar la observación médica.**

```{=latex}
\begin{center}
\includegraphics[width=\linewidth,height=0.72\textheight,keepaspectratio]{assets/frontend-family-before-observation.png}
\end{center}
```

```{=latex}
\clearpage
```

**E-03. Network: consulta GET de records al backend Render con respuesta HTTP 200.**

```{=latex}
\begin{center}
\includegraphics[width=\linewidth,height=0.72\textheight,keepaspectratio]{assets/frontend-api-records-headers.png}
\end{center}
```

```{=latex}
\clearpage
```

**E-04. Response de records: paciente y medición simulada coincidentes con el panel.**

```{=latex}
\begin{center}
\includegraphics[width=\linewidth,height=0.72\textheight,keepaspectratio]{assets/frontend-api-records-response.png}
\end{center}
```

```{=latex}
\clearpage
```

**E-05. Respuesta inicial de observations con texto y fecha de atención.**

```{=latex}
\begin{center}
\includegraphics[width=\linewidth,height=0.72\textheight,keepaspectratio]{assets/frontend-api-observation-before-reload.png}
\end{center}
```

```{=latex}
\clearpage
```

**E-06. Respuesta de observations desde el panel familiar después de recargar, según confirmación del usuario.**

```{=latex}
\begin{center}
\includegraphics[width=\linewidth,height=0.72\textheight,keepaspectratio]{assets/frontend-api-observation-after-reload.png}
\end{center}
```

```{=latex}
\clearpage
```

**E-07. Panel familiar después de recargar: observación y atención visibles.**

```{=latex}
\begin{center}
\includegraphics[width=\linewidth,height=0.72\textheight,keepaspectratio]{assets/frontend-family-observation-after-reload.png}
\end{center}
```

##### Evidencias históricas complementarias

Las imágenes siguientes se conservan como registro previo del backend y no sustituyen la secuencia documentada en FE-01 a FE-04.

\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/Backend_1.png}
\par

\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/Backend_2.png}
\par

\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/Backend_3.png}
\par

**Backend RESTful API:** https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/


#### 5.2.3.6. Services Documentation Evidence for Sprint Review

En el Sprint 3 se documentaron por primera vez los RESTful Web Services de VitaLink con **OpenAPI 3.1**, generado por **springdoc-openapi** a partir de los controladores de Spring Boot.

**Logros del Sprint en documentación:**

- Los 23 endpoints de los cuatro bounded contexts (IAM, Care, Providers y Enrollment) aparecen agrupados por etiqueta en Swagger UI.
- Cada endpoint muestra los esquemas de request y response.
- El esquema de seguridad `bearerAuth` permite probar desde el botón *Authorize* los endpoints que requieren sesión.
- La documentación está desplegada junto con el backend en Render, así que puede consultarse sin ejecutar el proyecto en local.

**Documentación desplegada:**

- [Swagger UI en Render](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html)
- [Especificación OpenAPI (JSON)](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs)

##### 5.2.3.6.1. Comprobación HTTP del despliegue público

**Entorno:** backend publicado en Render. **Fecha:** 28/11/2026, 17:05. Se enviaron diez peticiones HTTP al despliegue público; no se ejecutaron contra localhost. Las consultas no incluyeron tokens ni credenciales y no crearon ni modificaron registros. La petición POST de inicio de sesión utilizó un cuerpo vacío para comprobar la validación de entrada.

**Accesos comprobados:** [Swagger UI](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html) y [OpenAPI JSON](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs), ambos con HTTP 200. El contrato descargado declara OpenAPI 3.1.0, versión de API 1.0.0 y autenticación bearer de formato opaque. La respuesta HTML de Swagger confirma acceso a la página; no equivale a una prueba interactiva de todos sus controles.

| Caso | Petición pública | HTTP real | Respuesta y vínculo con OpenAPI |
|---|---|---:|---|
| API-01 | GET /swagger-ui/index.html | 200 | Página HTML de Swagger UI accesible. |
| API-02 | GET /v3/api-docs | 200 | Contrato OpenAPI 3.1.0; 24 rutas y 30 operaciones. |
| API-03 | GET /api/v1/clinics | 200 | Lista JSON de tres clínicas; operationId: clinics. |
| API-04 | GET /api/v1/doctors | 200 | Lista JSON de médicos; operationId: doctors. |
| API-05 | GET /api/v1/users/me | 401 | Sin sesión: se exige iniciar sesión; operationId: me. |
| API-06 | GET /api/v1/alerts | 401 | Sin sesión: acceso denegado; operationId: alerts. |
| API-07 | GET /api/v1/records | 401 | Sin sesión: acceso denegado; operationId: records. |
| API-08 | GET /api/v1/patients | 401 | Sin sesión: acceso denegado; operationId: patients. |
| API-09 | POST /api/v1/auth/sign-in | 400 | Body vacío: validación de email y password; operationId: signIn. |
| API-10 | GET /api/v1/medical-registry/AUDIT-NOT-A-LICENSE | 400 | Colegiatura de prueba inválida; operationId: find. |

**Ejemplos de respuestas reales guardadas**

Consulta de catálogo (`GET /api/v1/clinics`, HTTP 200):

```json
[
  {
    "id": "CL-01",
    "name": "Clínica Central"
  },
  {
    "id": "CL-02",
    "name": "Clínica San José"
  },
  {
    "id": "CL-03",
    "name": "Clínica Vida"
  }
]
```

Acceso sin sesión (`GET /api/v1/users/me`, HTTP 401; el mismo cuerpo se obtuvo al consultar alerts, records y patients sin token):

```json
{
  "status": 401,
  "detail": "Debes iniciar sesión."
}
```

Inicio de sesión con body `{}` (`POST /api/v1/auth/sign-in`, HTTP 400):

```json
{
  "detail": "email: must not be blank; password: must not be blank",
  "instance": "/api/v1/auth/sign-in",
  "status": 400,
  "title": "Bad Request"
}
```

Colegiatura inválida (`GET /api/v1/medical-registry/AUDIT-NOT-A-LICENSE`, HTTP 400):

```json
{
  "detail": "El número de colegiatura no es válido.",
  "instance": "/api/v1/medical-registry/AUDIT-NOT-A-LICENSE",
  "status": 400,
  "title": "Bad Request"
}
```

**Contraste con el contrato:** el OpenAPI descargado permite relacionar las peticiones con sus operationId y esquemas. Sin embargo, esas operaciones solo declaran respuestas exitosas; los errores 400 y 401 observados no están descritos en sus respuestas OpenAPI. Además, sign-up declara 200 en ese contrato, mientras la tabla histórica del informe indica 201; esa operación no se ejecutó en esta revisión. Estas diferencias se registran para actualizar las anotaciones del backend, sin sustituirlas por resultados esperados.

##### 5.2.3.6.2. Colección reproducible y separación de entornos

Se incorpora al repositorio la carpeta `docs/api` con estos archivos:

- `vitalink-public.postman_collection.json`: diez peticiones, pruebas de código HTTP y ejemplos con los cuerpos reales de las respuestas públicas obtenidas.
- `vitalink-public.postman_environment.json`: variable baseUrl del despliegue Render comprobado.
- `vitalink-local.postman_environment.json`: variable baseUrl de localhost:8080, preparada para uso local y marcada como no ejecutada.
- `public-results.json`: fecha de cada petición, método, URL, código obtenido, cuerpo, encabezados seleccionados, codificación y bytes originales en Base64.
- `openapi-public.json`: copia del contrato obtenido del despliegue en esta comprobación.
- `README.md`: instrucciones de importación y reproducción. El script `scripts/check_public_api.py` repite la captura HTTP y exporta la colección.

Para reproducir, importar la colección y seleccionar explícitamente el entorno público o local. Los ejemplos guardados pertenecen exclusivamente al despliegue público. No se presentan resultados locales como pruebas del servicio publicado.

**Cobertura pendiente:** los HTTP 401 comprueban protección sin sesión, no éxito autenticado por rol. La creación de cuentas, el registro familiar de Enrollment, los cambios de estado y las restricciones entre cuentas no se ejecutaron con esta colección. Las capturas autenticadas aportadas por el equipo para records y observations se documentan por separado en 5.2.3.5. El conjunto de estas evidencias no implica que se hayan ejecutado las 30 operaciones del contrato.

**Repositorio de Web Services:** https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend

**Commits relacionados con la documentación:**

| Commit Id | Commit Message | Aporte a la documentación |
|---|---|---|
| 691d3d2 | chore: crear proyecto base Spring Boot con Java y Lombok | Agrega la dependencia de springdoc-openapi en `pom.xml`. |
| 119f3f1 | chore: agregar configuracion y componentes compartidos | Crea `OpenApiConfiguration`: título, descripción, versión y esquema `bearerAuth`. |
| b0d0d7b | feat(iam): add authentication REST endpoints | Controlador IAM documentado con la etiqueta *IAM*. |
| ef9c516 | feat: add clinic care bounded context | Controlador Care documentado con la etiqueta *Care*. |
| a2932f7 | feat(providers): add clinics and doctors module | Controlador Providers documentado con la etiqueta *Providers*. |
| de1d76d | feat: agregar modulo registro familiar | Controlador Enrollment documentado con la etiqueta *Enrollment*. |

**Relación de endpoints:**

Todos los endpoints usan el [host del servicio en Render](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/). En la columna *Acceso*, **Público** significa que el endpoint no pide token. **Bearer** significa que debe enviarse el encabezado `Authorization: Bearer <token>`, obtenido con `sign-in`; si falta, la API responde `401`.

```{=latex}
\begin{landscape}
\footnotesize
```

| Bounded context | Verbo | Sintaxis de llamada | Acción | Parámetros | Acceso | Response |
|---|---|---|---|---|---|---|
| IAM | POST | /api/v1/auth/sign-up | Registra un usuario que no es familiar (por ejemplo, un médico); los familiares se registran en /api/v1/enrollment/families. | Body `SignUpResource`: name, email, password, role, phone (obligatorios); specialty, professionalLicense, practiceType, clinicId, doctorId, serviceType, age, location y consent según el rol. | Público | `201` con el usuario creado; `400` si role es family; `409` si el email o la colegiatura ya existen. |
| IAM | POST | /api/v1/auth/sign-in | Inicia sesión. | Body `SignInResource`: email, password. | Público | `200` `SessionResource`: token, tokenType, expiresAt y user. |
| IAM | POST | /api/v1/auth/sign-out | Cierra la sesión e invalida el token. | Header `Authorization`. | Bearer | `204` sin contenido. |
| IAM | GET | /api/v1/users/me | Devuelve el usuario de la sesión. | — | Bearer | `200` `UserResource`. |
| IAM | GET | /api/v1/users/{id} | Consulta un usuario por id. | Path `id`. | Bearer | `200` `UserResource`. |
| Providers | GET | /api/v1/clinics | Lista las clínicas. | — | Público | `200` lista de `ClinicResource` (id, name). |
| Providers | GET | /api/v1/doctors | Lista los médicos. | Query opcional `practiceType` y `clinicId`. | Público | `200` lista de `DoctorResource`. |
| Enrollment | POST | /api/v1/enrollment/families | Registra una familia con su paciente, su médico y sus signos vitales iniciales. | Body `RegisterFamilyResource`: name, email, password, phone y patient (`PatientEnrollmentResource` con initialVitals). | Público | `201` `FamilyEnrollmentResource`: userId, patientId. |
| Care | GET | /api/v1/patients | Lista los pacientes visibles para el usuario. | — | Bearer | `200` lista de `PatientResource`. |
| Care | GET | /api/v1/patients/{id} | Consulta un paciente. | Path `id`. | Bearer | `200` `PatientResource`. |
| Care | POST | /api/v1/patients | Registra un paciente. | Body `CreatePatientResource`: givenName, familyName, location, familyIds; age opcional. | Bearer | `201` `PatientResource`. |
| Care | GET | /api/v1/records | Lista las mediciones. | — | Bearer | `200` lista de `RecordResource`. |
| Care | POST | /api/v1/records | Registra una medición de un paciente. | Body `CreateRecordResource`: patientId, type, value; unit y note opcionales. | Bearer | `201` `RecordResource`. |
| Care | GET | /api/v1/measurementRanges | Lista los rangos de referencia de cada medición. | — | Bearer | `200` lista de `MeasurementRangeResource`. |
| Care | GET | /api/v1/alerts | Lista las alertas. | — | Bearer | `200` lista de `AlertResource`. |
| Care | GET | /api/v1/alerts/{id} | Consulta una alerta. | Path `id`. | Bearer | `200` `AlertResource`. |
| Care | POST | /api/v1/alerts | Crea una alerta de ayuda para un paciente. | Body `CreateHelpAlertResource`: patientId. | Bearer | `201` `AlertResource`. |
| Care | PATCH | /api/v1/alerts/{id} | Cambia el estado de una alerta y registra la intervención. | Path `id`; body `ChangeAlertStatusResource`: status (`PENDING`, `IN_REVIEW`, `ATTENDED`); note y expectedVersion opcionales. | Bearer | `200` `AlertResource` con la nueva versión. |
| Care | GET | /api/v1/interventions | Lista el historial de intervenciones sobre las alertas. | — | Bearer | `200` lista de `InterventionResource`. |
| Care | GET | /api/v1/caregivers | Lista los cuidadores. | — | Bearer | `200` lista de `CaregiverResource`. |
| Care | GET | /api/v1/care-relationships | Lista las relaciones de cuidado entre médico y paciente. | — | Bearer | `200` lista de `RelationshipResource`. |
| Care | POST | /api/v1/care-relationships | Invita a un paciente a una relación de cuidado. | Body `InvitePatientResource`: patientId. | Bearer | `201` `RelationshipResource`. |
| Care | POST | /api/v1/care-relationships/{id}/{decision} | Responde una invitación o termina la relación. | Path `id` y `decision` (`accept`, `reject` o `end`). | Bearer | `200` `RelationshipResource` con el nuevo estado. |

```{=latex}
\normalsize
\end{landscape}
```

**Ejemplos de request y response:**

*Inicio de sesión.* Se envía el email y la contraseña de una cuenta registrada (en el ejemplo, datos de muestra):

```http
POST /api/v1/auth/sign-in
Content-Type: application/json

{ "email": "familiar@ejemplo.com", "password": "********" }
```

La API responde `200` con un `SessionResource`. `token` es el valor que se envía después en el encabezado `Authorization: Bearer <token>`, `tokenType` indica el tipo de token, `expiresAt` marca el vencimiento de la sesión y `user` trae los datos del usuario autenticado. La API solo guarda en la base de datos el hash SHA-256 del token, no el token. Si las credenciales no son válidas, responde `401`.

*Consulta pública de clínicas.* `GET /api/v1/clinics` no requiere sesión, porque el formulario de registro lo usa para elegir la clínica. La respuesta real de la API desplegada es:

```json
[{"id":"CL-01","name":"Clínica Central"},
 {"id":"CL-02","name":"Clínica San José"},
 {"id":"CL-03","name":"Clínica Vida"}]
```

*Endpoint protegido sin token.* `GET /api/v1/users/me` sin el encabezado `Authorization` responde `401` con el cuerpo `{"status":401,"detail":"Debes iniciar sesión."}`. Así se comprueba que la seguridad de IAM protege los recursos.

**Capturas de la documentación desplegada:**

Swagger UI de la API desplegada en Render. Muestra los endpoints agrupados por bounded context, el botón *Authorize* y un candado en los endpoints que requieren token:

\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/Swagger_endpoints_sprint3.png}
\par

Respuesta de `GET /api/v1/clinics` en la API desplegada, consultada sin sesión:

\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth,keepaspectratio]{assets/Swagger_clinics_response.png}
\par

Respuesta de `GET /api/v1/users/me` sin token: la API rechaza la solicitud con `401`:

\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth,keepaspectratio]{assets/Swagger_users_me_401.png}
\par

#### 5.2.3.7. Software Deployment Evidence for Sprint Review
Durante el Sprint 3, VitaLink cuenta con tres productos digitales publicados de manera independiente: Landing Page, Frontend Web Application y Backend RESTful API.

Esta distribución permite separar la presentación pública del producto, la experiencia de los usuarios y el procesamiento de las operaciones del negocio.

##### Identificación de URL y comprobación de acceso

Las tres URL de publicación se identifican en los apartados de Landing Page, Frontend y Backend que siguen. La siguiente comprobación se realizó el 28/11/2026 mediante solicitudes HTTP GET anónimas. En el caso del backend se consultó Swagger UI como página de acceso a su documentación.

| Producto | Acceso consultado | Resultado de la comprobación |
|---|---|---|
| Landing Page | [GitHub Pages](https://codebrokers-vitalink.github.io/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/) | HTTP 200. El servidor respondió a la solicitud. |
| Frontend Web Application | [Aplicación en Render](https://vitalink-frontend-963x.onrender.com/) | HTTP 200. El servidor respondió a la solicitud. |
| Backend RESTful API | [Swagger UI en Render](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html) | Tiempo de espera agotado en dos intentos. Disponibilidad no confirmada en esta comprobación. |

HTTP 200 confirma la respuesta de la URL consultada; no acredita los flujos autenticados ni el funcionamiento de los botones de la Landing Page. El tiempo de espera de Swagger se conserva como resultado de la comprobación, sin concluir que la URL sea incorrecta. En una comprobación posterior del mismo día, Swagger UI y OpenAPI respondieron HTTP 200; los resultados y la colección están registrados en 5.2.3.6.1 y 5.2.3.6.2.

##### Landing Page

La Landing Page se encuentra publicada mediante GitHub Pages y presenta la propuesta de valor de VitaLink para sus segmentos objetivo.

Contiene información dirigida a familiares y proveedores de salud, así como enlaces de acceso a la aplicación web.

**URL pública:**

<https://codebrokers-vitalink.github.io/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/>

**Evidencia:**
\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/LandingFamilia.png}
\par

##### Matriz de revisión responsive de la Landing Page

**Fuente y alcance:** cinco capturas proporcionadas por Yazid Said Conde e incorporadas al informe el 28/11/2026. Las resoluciones corresponden al viewport indicado en la barra de emulación, no al tamaño del archivo PNG. Las imágenes muestran la vista en español para médicos. La fecha de captura, el navegador y su versión no aparecen identificados en los archivos aportados.

Se revisó visualmente la disposición del encabezado, los textos, los accesos y las imágenes presentes en cada captura. Los resultados describen el área visible; no acreditan el comportamiento de toda la página, la apertura del menú ni la navegación al pulsar los botones.

| Caso | Resolución (px) | Resultado visual | Observación de accesos y contenido |
|---|---|---|---|
| R-01 | 360 × 800 | Conforme en el área visible. | Encabezado compacto con menú, idioma y selector de audiencia. Título y descripción distribuidos en varias líneas; los dos botones se apilan y se leen completos. |
| R-02 | 390 × 844 | Conforme en el área visible. | Se mantiene la disposición móvil. Los botones «Unirme como proveedor» y «Solicitar información técnica» aparecen completos y separados. |
| R-03 | 768 × 1024 | Muestra visual de tableta registrada. | Se observan encabezado compacto, selector de audiencia, accesos principales en una fila, indicadores y una imagen debajo del contenido textual. |
| R-04 | 1366 × 768 | Conforme en el área visible. | Menú horizontal, contenido en dos columnas e imagen a la derecha. Ambos accesos principales se mantienen dentro del área visible. |
| R-05 | 1920 × 1080 | Conforme en el área visible. | Contenido centrado, dos columnas y comienzo de la sección siguiente. Menú, selector de audiencia, idiomas y botones son visibles. |

**Resultado de la revisión:** las capturas evidencian cambios de disposición entre móvil, tableta y escritorio. No se aprecian recortes laterales del contenido mostrado. Las capturas estáticas documentan las muestras visibles; no permiten verificar la totalidad del contenido, descartar desbordamiento horizontal en otras secciones ni confirmar el destino de los accesos. Queda pendiente probar los clics, el menú desplegable, el cambio de audiencia e idioma y el recorrido completo de la página.

**Capturas por resolución**

```{=latex}
\clearpage
```

**R-01 · 360 × 800 px**

```{=latex}
\begin{center}
\includegraphics[width=0.9\linewidth,height=0.7\textheight,keepaspectratio]{assets/landing-responsive-360x800.png}
\end{center}
```

```{=latex}
\clearpage
```

**R-02 · 390 × 844 px**

```{=latex}
\begin{center}
\includegraphics[width=0.9\linewidth,height=0.7\textheight,keepaspectratio]{assets/landing-responsive-390x844.png}
\end{center}
```

```{=latex}
\clearpage
```

**R-03 · 768 × 1024 px**

```{=latex}
\begin{center}
\includegraphics[width=0.9\linewidth,height=0.7\textheight,keepaspectratio]{assets/landing-responsive-768x1024-v2.png}
\end{center}
```

```{=latex}
\clearpage
```

**R-04 · 1366 × 768 px**

```{=latex}
\begin{center}
\includegraphics[width=0.9\linewidth,height=0.7\textheight,keepaspectratio]{assets/landing-responsive-1366x768.png}
\end{center}
```

```{=latex}
\clearpage
```

**R-05 · 1920 × 1080 px**

```{=latex}
\begin{center}
\includegraphics[width=0.9\linewidth,height=0.7\textheight,keepaspectratio]{assets/landing-responsive-1920x1080.png}
\end{center}
```

##### Frontend Web Application

La Frontend Web Application fue desarrollada mediante Angular y cuenta con una URL de publicación en Render.

La aplicación se compila para producción y utiliza la dirección HTTPS del Backend para realizar las solicitudes correspondientes a los servicios RESTful.

**URL pública:**

<https://vitalink-frontend-963x.onrender.com/>

**Evidencias:**
\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/Frontend_patient_1.png}
\par

\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/Frontend_medic_1.png}
\par

##### Backend RESTful API

El Backend de VitaLink está desarrollado con Java y Spring Boot y cuenta con una URL pública en Render.

Se realizo el despliegue mediante Docker, persistencia utilizando TiDB Cloud y variables de entorno para la conexión a la base de datos y la autorización de solicitudes provenientes del Frontend.

**URL pública:**

<https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/>

**Repositorio:**

<https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend>

**Evidencias:** 
\par
\vspace{0.3cm}
\noindent
\includegraphics[width=\linewidth, height=0.75\textheight, keepaspectratio]{assets/Backend_render.png}
\par

#### 5.2.3.8. Team Collaboration Insights during Sprint

Durante el Sprint 3, el equipo trabajó con GitFlow en tres repositorios: Backend, Frontend y Report. Cada aporte se desarrolló en una rama `feature/*` creada desde `develop` y se integró mediante Pull Request. La matriz relaciona a cada integrante con su tarea, su rama, su PR o commit y quién lo integró.

::: {.sprint-collaboration}

| Integrante | Tarea o historia | Rama | Commit / PR | Integró | Resultado |
|---|---|---|---|---|---|
| Yazid Said | S3-T01 · base del backend | `feature/arquitectura-de-carpetas-base` | [Backend PR #1](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/1) | Yazid Said | Merge en `develop` el 02/11 |
| Deiby Vargas | S3-T02 · IAM (TS-11) | `feature/iam-authentication` | [Backend PR #3](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/3), cinco commits del `8bfd566` al `b0d0d7b` | Yazid Said | Merge en `develop` el 03/11 |
| Pablo Martinez | S3-T03 · Care (TS-02, TS-04, TS-05) | `feature/clinic-care` | [Backend PR #4](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/4), commit `ef9c516` | Pablo Martinez | Merge en `develop` el 03/11 |
| Fernando Contreras | S3-T04 · Providers | `feature/providers` | [Backend PR #5](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/5), commits `a2932f7` y `38b02d3` | Fernando Contreras | Merge en `develop` el 04/11 |
| Kirk Quiliano | S3-T05 · registro familiar | `feature/registro-familiar` | Commit `de1d76d` en el [Backend PR #6](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/6) | Yazid Said | Merge en `develop` el 04/11 |
| Yazid Said | S3-T06 · integración del frontend | `feature/register-integration` | [Frontend PR #6](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/6), commit `6be0699` | Yazid Said | Merge en `develop` el 04/11 |
| Yazid Said | S3-T07 y S3-T08 · despliegue y catálogos | `develop` | Commits `ada664f`, `ccc914f`, `e8bd635`, `ef947f4` y `3bb8f77` | Yazid Said | Publicado en Render del 08/11 al 10/11 |
| Kirk Quiliano | Informe · 5.2.3.1 a 5.2.3.3 | `feature/53-sprint-3-documentation` | [Report PR #40](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/pull/40) | Kirk Quiliano | Merge en `develop` el 08/11 |
| Fernando Contreras | Informe · validación y video del producto | `feature/53-validation-and-product-video` | [Report PR #41](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/pull/41) | Fernando Contreras | Merge en `develop` el 13/11 |
| Deiby Vargas | Informe · 5.2.3.4, 5.2.3.6 y bibliografía | `feature/sprint-3-development-services-evidence` | [Report PR #42](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/pull/42) | Yazid Said | Merge en `develop` el 13/11 |
| Yazid Said | Informe · preguntas de las entrevistas de validación | `feature/validations-interviews` | [Report PR #43](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/pull/43) | Yazid Said | Merge en `develop` el 13/11 |

:::

**Revisión de los PR.** GitHub no registra revisiones formales (*reviews*) en estos PR. La integración se hizo en orden y el coordinador revisó cada parte por mensaje antes de avisar al siguiente integrante, según el reparto del 02/11/2026. Para el Sprint 4 se mantiene la columna «Integró» como evidencia verificable de quién aceptó cada cambio.

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth]{assets/sprint3-backend-prs.png}
\caption{Pull Requests del backend creados entre el 01/11 y el 14/11/2026, con su autor.}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth]{assets/sprint3-report-prs.png}
\caption{Pull Requests del informe del Sprint 3, uno por bloque de documentación.}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth,height=0.8\textheight,keepaspectratio]{assets/sprint3-frontend-commits.png}
\caption{Commits del frontend en \texttt{develop} entre el 01/11 y el 14/11/2026.}
\end{figure}

### 5.2.4. Sprint 4

El Sprint 4 respondió a la revisión del AV2 y amplió la atención clínica de VitaLink: observaciones del médico sobre el paciente, avisos para médico y familiar, estado de atención visible para ambos y validación de la colegiatura en el registro médico. El equipo trabajó con cuatro integrantes.

#### 5.2.4.1. Sprint Planning 4

La planificación se hizo de forma asíncrona en el chat del equipo. Los mensajes citados en la ficha son el registro fechado de los acuerdos; la sección 5.2.4.8 relaciona cada acuerdo con su rama y su PR.

| Sprint # | Sprint 4 |
|---|---|
| **Sprint Planning Background** | |
| **Date** | 25/11/2026, de 10:09 a. m. a 10:33 a. m. (inicio y reparto). Alcance funcional confirmado el 28/11/2026 a las 5:47 p. m. |
| **Location** | Chat del equipo (WhatsApp), planificación asíncrona. |
| **Prepared By** | Deiby Juan Vargas Manchinelli (poluxbinPe), a cargo de la gestión del Sprint. |
| **Attendees (to planning meeting)** | Yazid Said Conde, Kirk Douglas Quiliano Motta, Pablo Martinez Gaona y Deiby Juan Vargas Manchinelli. |
| **Sprint 3 Review Summary** | Se cerraron TS-02, TS-04, TS-05 y TS-11 (13 SP): IAM con sesiones bearer, contexto Care con alertas, transiciones e intervenciones, y frontend integrado, desplegado en Render con TiDB. El 25/11/2026 el equipo recibió la revisión del AV2 (13.30/20), que observó la falta de registros fechados del Sprint Planning 3 y de una matriz integrante–tarea–PR. |
| **Sprint 3 Retrospective Summary** | Mantener: integración por partes y en orden mediante PR, y despliegue continuo en Render. Mejorar: registrar cada acuerdo con fecha, relacionar cada PR con su tarea y con quien lo integra, y repartir el informe por partes con responsables explícitos. Estos acuerdos se aplicaron en este Sprint. |
| **Sprint Goal & User Stories** | |
| **Sprint 4 Goal** | Nuestro enfoque está en que el médico registre observaciones y marque la atención de su paciente, que el médico y el familiar reciban avisos de esas acciones y que solo se registren médicos con una colegiatura válida. Creemos que esto da al familiar un seguimiento claro de la atención y al equipo clínico una constancia auditable. Esto se confirmará cuando el recorrido E4-01 a E4-05 de 5.2.4.5 se ejecute en el despliegue público. |
| **Sprint 4 Velocity** | Alcance planificado: 11 SP. Completado: 6 SP (US-16, US-15 y US-04). TS-10 queda parcial y vuelve al Product Backlog. |
| **Sum of Story Points** | 11 SP: US-16 (2), US-15 (3), US-04 (1) y TS-10 (5), según la línea base de 3.3. |

**Registro fechado de los acuerdos**

1. 25/11/2026, 10:09 a. m.: el coordinador abre el Sprint 4 y pide avanzar el informe de la siguiente entrega.
2. 25/11/2026, 10:32 a. m.: se publica el reparto del informe en cuatro partes y a las 10:33 a. m. la encuesta para elegirlas. Parte 1, gestión del Sprint: Deiby Vargas; Parte 2, implementación y despliegue: Pablo Martinez; Partes 3 y 4, requisitos, validación, arquitectura y revisión final: Kirk Quiliano (confirmado el 26/11/2026, 11:16 a. m.).
3. 25/11/2026, 8:11 p. m.: el coordinador comparte la revisión del AV2, que se toma como entrada de la retrospectiva.
4. 28/11/2026, 5:47 p. m.: el coordinador fija el alcance funcional del Sprint: comentarios entre médico y paciente, notificaciones para ambos, estados del paciente definidos por el médico y validación de la colegiatura en el registro médico.
5. 29/11/2026, 9:37 p. m.: sesión de revisión del Sprint 4 por Google Meet con Pablo Martinez, Yazid Said, Kirk Quiliano y Deiby Vargas. El equipo recorrió el código del Backend; en la captura se revisa la configuración de seguridad del contexto IAM (`SecurityConfiguration.java`), que define las rutas públicas, la sesión bearer y las respuestas 401 y 403.

\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{assets/sprint4-review-meet.png}
\caption{Sesión de revisión del Sprint 4 en Google Meet, 29/11/2026 a las 9:37 p. m., con los cuatro integrantes revisando el código del Backend.}
\end{figure}

**Trabajo adicional no planificado.** Entre el 28/11 y el 29/11/2026 se agregó la simulación de emergencias con la dirección del paciente y la solicitud de ambulancia controlada por el médico, relacionada con US-26. No formó parte del compromiso y no suma a la velocidad del Sprint; se registra en 5.2.4.3.

#### 5.2.4.2. Aspect Leaders and Collaborators

Cada aspecto del Sprint 4 tiene un **Leader (L)**, responsable de su resultado, y **Collaborators (C)**, que aportan revisión o insumos. La distribución sigue el reparto fechado de 5.2.4.1 y la autoría registrada en GitHub.

| Team Member | GitHub Username | Observaciones y estados (US-16, US-15) | Avisos (TS-10) | Validación de colegiatura (US-04) | Despliegue y evidencia de ejecución | Requisitos, validación y arquitectura | Gestión del Sprint |
|---|---|---|---|---|---|---|---|
| Yazid Said Conde | BL4Z3K4D | L | L | L | C | C | C |
| Pablo Martinez Gaona | de123kl / Delzekl | C | C | C | L |  |  |
| Kirk Douglas Quiliano Motta | Kirkcito |  |  |  | C | L | C |
| Deiby Juan Vargas Manchinelli | poluxbinPe |  |  |  |  | C | L |

**L:** Leader · **C:** Collaborator

Yazid lideró la implementación en el backend y el frontend. Pablo probó el recorrido en Render y documentó la implementación, la ejecución y el despliegue. Kirk actualizó los requisitos, la validación, la arquitectura y la documentación de servicios. Deiby gestionó la planificación, el backlog y la trazabilidad del Sprint.

#### 5.2.4.3. Sprint Backlog 4

El Sprint Backlog 4 descompone las historias comprometidas en tareas de implementación y de documentación. Cada tarea se relaciona con su commit o PR; el estado corresponde al merge en `develop` (la hora de los commits está en UTC). La estimación en horas es una referencia registrada al planificar según el alcance de cada tarea, no una medición del tiempo invertido.

```{=latex}
\begin{landscape}
\footnotesize
```

| Sprint # | Story Id | Story Title | Task Id | Task Title | Task Description | Estimation (Hours) | Assigned To | Status |
|---|---|---|---|---|---|---:|---|---|
| Sprint 4 | US-16, US-15 | Observación y estado de atención | S4-T01 | Observaciones en el backend | Registro, consulta y atención de observaciones por paciente, con bloqueo del paciente al guardar (commits `7d77b42` y `a99d9a4`, Backend PR #8). | 8 | Yazid Said | Done (25/11) |
| Sprint 4 | TS-10 | Notificaciones diferenciadas por rol | S4-T02 | Avisos por destinatario | Aviso interno al familiar y al médico por cada observación, lectura del aviso y correo en cola (Backend PR #8). | 6 | Yazid Said | Done (25/11) |
| Sprint 4 | US-04 | Unirme como proveedor de salud | S4-T03 | Validación de colegiatura | Consulta de un catálogo ficticio de colegiaturas antes de crear la cuenta del médico (Backend y Frontend PR #8). | 4 | Yazid Said | Done (25/11) |
| Sprint 4 | US-16, US-15, TS-10 | Observación, estado y avisos | S4-T04 | Interfaz de observaciones y avisos | Formulario de observación en la ficha del paciente, botón de atención y bandeja de avisos (commit `c47a329`, Frontend PR #8). | 8 | Yazid Said | Done (25/11) |
| Sprint 4 | US-16 | Agregar una observación | S4-T05 | Compatibilidad con TiDB | Ajuste de la consulta de bloqueo que fallaba al guardar observaciones en TiDB (commit `3184565`). | 2 | Yazid Said | Done (28/11) |
| Sprint 4 | US-16, US-15 | Observación y estado de atención | S4-T06 | Prueba del recorrido en Render | Ejecución de E4-01 a E4-05 con cuentas ficticias y registro de las respuestas HTTP (5.2.4.5). | 4 | Pablo Martinez | Done (28/11) |
| Sprint 4 | — | Informe | S4-T07 | Implementación y despliegue | Secciones 5.1, 5.2.4.4, 5.2.4.5 y 5.2.4.7 (Report PR #46). | 6 | Pablo Martinez | Done (28/11) |
| Sprint 4 | — | Informe | S4-T08 | Requisitos y validación | Capítulos I a III, User Stories, Product Backlog, 5.3, 5.4 y conclusiones (Report PR #44). | 8 | Kirk Quiliano | Done (26/11) |
| Sprint 4 | — | Informe | S4-T09 | Arquitectura y servicios | Capítulo IV, diagramas C4, de clases y de base de datos, 5.2.4.6, Student Outcome y anexos (Report PR #45). | 8 | Kirk Quiliano | Done (26/11) |
| Sprint 4 | — | Informe | S4-T10 | Enlaces del informe | Corrección de los enlaces internos y externos del documento (rama `feature/fix-links`). | 3 | Yazid Said | Done (28/11) |
| Sprint 4 | — | Informe | S4-T11 | Gestión del Sprint | Pendientes del Sprint 3, 5.2.4.1 a 5.2.4.3, 5.2.4.8 y registro de versiones (rama `feature/sprint-4-management`). | 6 | Deiby Vargas | Done (29/11) |
| Sprint 4 | US-26 | Pedir ayuda rápido en una urgencia | S4-T12 | Simulación de emergencias (no planificada) | Emergencia simulada con la dirección del paciente y solicitud de ambulancia solo para pacientes críticos y confirmada por el médico (commits `0d25ec5`, `8c3cf6c`, `9cdd703` y `2618483`). | 5 | Yazid Said | Done (29/11) |
| Sprint 4 | US-11 | Resumen inicial de pacientes | S4-T13 | Tarjetas de pacientes (no planificada) | Pacientes en tarjetas con filtros y corrección del panel principal (commits `515fb6f` y `0f82626`). | 3 | Yazid Said | Done (29/11) |

```{=latex}
\normalsize
\end{landscape}
```

**Total estimado:** 71 horas en trece tareas; 63 corresponden al alcance planificado (S4-T01 a S4-T11).

**Estado de las historias**

| Story Id | Historia | SP | Estado al cierre | Evidencia |
|---|---|---:|---|---|
| US-16 | Agregar una observación | 2 | Terminada | E4-04 en 5.2.4.5 |
| US-15 | Marcar como revisada o atendida | 3 | Terminada | E4-05 en 5.2.4.5 |
| US-04 | Unirme como proveedor de salud | 1 | Terminada | E4-02 y E4-03 en 5.2.4.5 |
| TS-10 | Notificaciones diferenciadas por rol | 5 | Parcial: avisos internos por destinatario y correo en cola; faltan SMS y push con plantilla por rol y la entrega verificada del correo | 5.2.4.6, `GET /notifications` |
| **Total** | | **11** | **6 SP terminados de 11 comprometidos** | |

**Sprint Board 4:** el Sprint 4 no usó un tablero de Trello independiente. Las tareas se siguieron con las ramas y los Pull Requests de cada repositorio, que se muestran en 5.2.4.8.

#### 5.2.4.4. Development Evidence for Sprint Review

Se revisaron las ramas `main` del [frontend (53badd4)](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/commit/53badd467edd274128be7d89b087023b05e2eccd) y del [backend (006d93c)](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/006d93c1a01b1d58428956f0cd87abe5f6206426). Los commits identifican los cambios de cada componente.

| Cambio | Implementación revisada | Evidencia en GitHub |
|---|---|---|
| Observaciones médicas y avisos | Angular permite registrar observaciones desde la ficha del paciente y consultar los avisos del usuario. Spring Boot expone las operaciones de registro, consulta, atención y lectura. | Frontend [c47a329](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/commit/c47a329), [PR #8](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/8). Backend [7d77b42](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/7d77b42), [PR #8](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/8). |
| Validación del registro médico | El formulario consulta la colegiatura. El backend compara el número y el nombre con un catálogo ficticio versionado en JSON antes de crear la cuenta. | Frontend [c47a329](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/commit/c47a329). Backend [7d77b42](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/7d77b42). |
| Organización de los servicios | El backend separa comandos y consultas de observaciones, persistencia JPA y adaptadores de correo y catálogo. | Backend [a99d9a4](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/a99d9a4). |
| Compatibilidad con TiDB | Se ajustó la consulta de bloqueo del paciente que se ejecuta al guardar una observación. | Backend [3184565](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/3184565), integrado en `main` mediante [006d93c](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/006d93c). |

La primera integración del frontend a `main` se realizó mediante el [PR #9](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/9). El [PR #9 del backend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/9) integró la implementación antes del ajuste de TiDB. Los alcances de ejecución y despliegue se registran en 5.2.4.5 y 5.2.4.7.

Revisión posterior del código, consultada el 29/11/2026. Los siguientes commits llegaron a `main` después del corte de observaciones.

| Repositorio y rama | Commit y fecha de autor (Lima) | Implementación |
|---|---|---|
| Backend · `feature/notificaciones-emergencia-paciente` | [0d25ec5](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/0d25ec5) · 28/11/2026 | Simulación de emergencia con dirección del paciente. |
| Frontend · `feature/pacientes-prioridad-notificaciones` | [515fb6f](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/commit/515fb6f) · 28/11/2026 | Directorio por tarjetas con filtros y nuevo acceso visual a notificaciones. |
| Backend · `feature/solicitud-ambulancia-por-medico` | [8c3cf6c](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/8c3cf6c) · 29/11/2026 | Restringe la creación a médicos autorizados y comprueba gravedad. |
| Frontend · `feature/solicitud-ambulancia-por-medico` | [2618483](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/commit/2618483) · 29/11/2026 | Habilita la acción de solicitud simulada en el panel médico cuando el contexto lo permite. |

Las integraciones de ese corte se identifican en [Backend cd9a8e9](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/cd9a8e9) y [Frontend 603a17b](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/commit/603a17b). La publicación de la ruta de simulaciones se constata en 5.2.4.6. Se requiere el identificador del despliegue para asociarlo con un commit exacto.

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-frontend-pulls.png}
\caption{Solicitudes de cambio del frontend para el corte de observaciones, GitHub, 29/11/2026.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-backend-pulls.png}
\caption{Solicitudes de cambio del backend para el corte de observaciones, GitHub, 29/11/2026.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-landing-commits.png}
\caption{Historial de main de la Landing Page, GitHub, 29/11/2026.}
\end{figure}
```

#### 5.2.4.5. Execution Evidence for Sprint Review

El 28/11/2026 se probó la aplicación desplegada en Render. Se registraron un médico independiente y un familiar vinculados al mismo paciente ficticio, con cuatro mediciones simuladas.

| Caso | Acción | Resultado observado |
|---|---|---|
| E4-01 · Entrada a la aplicación | Desde la landing, abrir «Unirme como proveedor» en Médicos y «Comenzar ahora» en Familiares. | Ambos botones abrieron la raíz de la aplicación en Render, que presenta «Iniciar sesión». |
| E4-02 · Catálogo médico | En [Swagger UI](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html), abrir `GET /api/v1/medical-registry` y ejecutar con `Try it out`. | HTTP 200. El JSON devolvió cinco registros con los campos `professionalLicense` y `name`. El catálogo es ficticio. |
| E4-03 · Acceso por rol | Validar la colegiatura ficticia, registrar las cuentas e iniciar sesión por separado. | El médico accedió a `/doctor/dashboard` y encontró al paciente en «Pacientes asignados». El familiar accedió a `/family/dashboard` y vio el mismo paciente. |
| E4-04 · Envío y consulta de una observación | En la ficha del paciente, ingresar «Prueba de Sprint 4: observación ficticia para verificar persistencia.» y pulsar «Enviar observación». Recargar el panel familiar. | El panel médico confirmó el envío. El familiar vio el texto y un aviso interno. El GET autenticado de observaciones del paciente devolvió HTTP 200 y el texto guardado. |
| E4-05 · Atención y persistencia | Pulsar «Marcar paciente como atendido» desde la ficha médica. Volver a iniciar sesión como familiar, recargar su panel y repetir la consulta. | El familiar siguió viendo el texto y el estado «Atendido». El nuevo GET devolvió HTTP 200 con el mismo ID y el campo `attendedAt` registrado. |

El archivo `sprint4-observation-results.json` de `docs/api/` conserva los GET de antes y después de marcar la revisión como atendida. Se registró a las 6:49 p. m. y pasó a atendida a las 6:50 p. m. (hora de Lima).

La aplicación confirmó las dos escrituras en pantalla. Los códigos HTTP registrados corresponden a las consultas ejecutadas en Swagger. El correo figuró en cola en la interfaz y su entrega queda sin verificar. El contrato de las operaciones se detalla en 5.2.4.6.

##### Capturas de la prueba de ejecución

Las figuras muestran una segunda ejecución del flujo en Render con un paciente ficticio distinto. El registro HTTP enlazado en esta sección corresponde a la primera ejecución.

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{assets/E4-04-panel-medico.png}
\caption{E4-04. Panel médico con la confirmación de envío y el texto de la observación guardada.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{assets/E4-05-panel-familiar.png}
\caption{E4-05. Panel familiar tras recargar, con la misma observación y el estado «Atendido».}
\end{figure}
```

##### Comprobación pública del 29/11/2026

En Chrome con Playwright se pulsaron los CTA «Unirme como proveedor» y «Comenzar ahora». Los dos llevaron a la pantalla de inicio de sesión. Se abrió el registro familiar y se avanzó hasta la validación vacía de «Tus datos». También se abrió el registro médico y se comprobó la presentación de especialidad, colegiatura y tipo de práctica. Las rutas directas `/family/dashboard` y `/doctor/dashboard` volvieron al inicio de sesión desde un navegador sin sesión.

Las imágenes de paneles E4-04 y E4-05 corresponden a las ejecuciones del equipo del 28/11. En la comprobación del 29/11 se reprodujeron los pasos públicos y los GET sin sesión. Quedan por ejecutar los recorridos de panel y simulación con una sesión de demostración autorizada. El video de navegación del Sprint 4 requiere un enlace verificado.

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-ux-family-enrollment.png}
\caption{Registro público del familiar con paciente, primer paso, 29/11/2026.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-ux-doctor-enrollment.png}
\caption{Registro público del médico y campo de colegiatura, 29/11/2026.}
\end{figure}
```

#### 5.2.4.6. Services Documentation Evidence for Sprint Review

El contrato de la API de VitaLink incorpora el registro de observaciones médicas, las notificaciones por destinatario y el catálogo ficticio de colegiaturas. La revisión cotejó los controllers, resources, servicios y configuración de seguridad del Backend. La integración de estas funciones se identifica en los commits [7d77b42](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/7d77b42) y [a99d9a4](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/commit/a99d9a4), incluidos mediante el [PR 8](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/8). El Anexo A identifica la revisión completa.

Las rutas de servicio se publican bajo `/api/v1` en el [backend de Render](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/).

**Versión de la documentación:** 1.0.0, definida en `OpenApiConfiguration`.

**Referencias:** [Swagger UI](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html), [OpenAPI JSON](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs) y [repositorio de Web Services](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend).

En las tablas, todas las rutas son relativas a la base indicada. Las operaciones privadas usan `Authorization: Bearer <token>` con token opaco y sin sesión válida devuelven 401. Las tablas combinan el contrato publicado y la revisión de controladores y servicios. Los errores adicionales provienen del código, salvo donde se registra una respuesta HTTP observada.

```{=latex}
\begin{landscape}
\footnotesize
```

##### IAM

| Método y ruta | Acción y entrada | Permiso | Respuesta del contrato |
|---|---|---|---|
| `POST /auth/sign-up` | Alta con nombre, email, contraseña, teléfono y rol. Médico: colegiatura, especialidad y tipo de práctica; clínica si corresponde. | Público. Familiares usan Enrollment. | El código devuelve 201 al crear. OpenAPI declara 200 con esquema genérico. El código también contempla 400 y 409. |
| `POST /auth/sign-in` | Email y contraseña. | Público. | 200 `SessionResource` con token, tipo, vencimiento y usuario; 400/401. |
| `POST /auth/sign-out` | Invalida la sesión indicada en la cabecera. | Sesión. | 204 sin cuerpo. |
| `GET /users/me` | Devuelve el perfil de la sesión. | Titular. | 200 `UserResource` con ID, nombre, rol y datos del perfil. |
| `GET /users/{id}` | Consulta por ID de usuario. | Titular. | 200 `UserResource`; 404 si el ID no corresponde al titular. |

##### Providers y Enrollment

| Método y ruta | Acción y entrada | Permiso | Respuesta del contrato |
|---|---|---|---|
| `GET /clinics` | Lista clínicas. Sin parámetros. | Público. | 200 lista `ClinicResource` con ID y nombre. |
| `GET /doctors` | Lista médicos. Query opcional `practiceType` y `clinicId`. | Público. | 200 lista `DoctorResource` con ID, nombre, especialidad, práctica, clínica y estado de verificación. |
| `GET /medical-registry` | Lista el catálogo ficticio de colegiaturas. | Público. | 200 lista `RegisteredDoctorResource` con colegiatura y nombre. |
| `GET /medical-registry/{license}` | Busca una colegiatura en el catálogo por número. | Público. | 200 `RegisteredDoctorResource`; 400 si el número no se encuentra. |
| `POST /enrollment/families` | Registra cuenta y paciente con médico, consentimiento y valores simulados iniciales. | Público. | 201 `FamilyEnrollmentResource` con IDs de cuenta y paciente; 400/409. |

##### Care · pacientes, mediciones y alertas

| Método y ruta | Acción y entrada | Permiso | Respuesta del contrato |
|---|---|---|---|
| `GET /patients` | Lista los pacientes visibles. | Sesión; filtrado por vínculo. | 200 lista `PatientResource` con ficha, IDs relacionados y última medición. |
| `GET /patients/{id}` | Lee la ficha por ID de paciente. | Sesión; paciente visible. | 200 `PatientResource`; 404 si no existe o no es visible. |
| `POST /patients` | Crea ficha con nombres, ubicación, edad y `familyIds`. | Médico. | 201 `PatientResource`; 400/403. |
| `GET /records` | Lista mediciones de los pacientes visibles. | Sesión; filtrado por vínculo. | 200 lista `RecordResource` con tipo, valor, unidad, fecha y origen. |
| `POST /records` | Crea medición con `patientId`, `type`, `value` y opcionalmente `unit` y `note`. | Médico con acceso al paciente. | 201 `RecordResource`; 400/403/404. |
| `GET /measurementRanges` | Lista el catálogo de rangos por tipo. | Sesión. | 200 lista `MeasurementRangeResource` con rangos y unidades. |
| `GET /alerts` | Lista alertas de los pacientes visibles. | Sesión; filtrado por vínculo. | 200 lista `AlertResource` con gravedad, estado, lectura vinculada y versión. |
| `GET /alerts/{id}` | Consulta alerta por ID. | Sesión; paciente visible. | 200 `AlertResource`; 404 si no se encuentra o no hay vínculo válido. |
| `POST /alerts` | Crea solicitud de ayuda con `patientId`. | Sesión; paciente visible. | 201 `AlertResource`; 400/404/409. |
| `PATCH /alerts/{id}` | Envía `status`, `note` y `expectedVersion`; atención exige nota y registra intervención. | Médico con vínculo. | 200 `AlertResource` actualizado; 400/403/404/409. |
| `GET /interventions` | Lista cambios vinculados a alertas visibles. | Sesión; filtrado por vínculo. | 200 lista `InterventionResource` con autor, transición, fecha y nota. |

##### Care · relaciones, observaciones y avisos

| Método y ruta | Acción y entrada | Permiso | Respuesta del contrato |
|---|---|---|---|
| `GET /caregivers` | Lista cuidadores en la vista autorizada. | Sesión; pacientes visibles. | 200 lista `CaregiverResource`, con nombre, contacto e IDs relacionados. |
| `GET /care-relationships` | Lista las relaciones de cuidado. | Sesión; filtrado por rol y vínculo. | 200 lista `RelationshipResource` con IDs, estado y fechas. |
| `POST /care-relationships` | Invita a vincular un paciente; cuerpo con `patientId`. | Médico. | 201 `RelationshipResource`; 400/403/404/409. |
| `POST /care-relationships/`\allowbreak{}`{id}/{decision}` | Cambia el vínculo; decisión `accept`, `reject` o `end`. | Familiar vinculado o titular; el médico vinculado puede terminar. | 200 `RelationshipResource`; 400/403/404/409. |
| `GET /patients/{id}/`\allowbreak{}`observations` | Lista observaciones por paciente. | Sesión; paciente visible. | 200 lista `ObservationResource` con autor, texto y fechas; 404. |
| `POST /patients/{id}/`\allowbreak{}`observations` | Registra observación; cuerpo con `text` de hasta 2000 caracteres. | Médico responsable. | 201 `ObservationResource`; 400/403/404. |
| `POST /patients/`\allowbreak{}`{id}/observations/`\allowbreak{}`{observationId}/attend` | Registra la atención de la observación más reciente y las alertas cubiertas. Sin cuerpo. | Médico responsable y autor. | 200 `ObservationResource` con `attendedAt`; 403/404/409. |
| `GET /notifications` | Lista avisos del destinatario de la sesión. | Titular. | 200 lista `NotificationResource` con referencia a observación, lectura y estado de correo. |
| `GET /patients/{patientId}/`\allowbreak{}`emergencies` | Lista simulaciones del paciente; `patientId` obligatorio. | Sesión; paciente visible. | 200, arreglo de `EmergencySimulationResource`. |
| `POST /patients/{patientId}/`\allowbreak{}`emergencies` | Registra una solicitud simulada. `patientId` obligatorio. Sin cuerpo. | Médico con acceso al paciente. | 201 `EmergencySimulationResource`; 400 si falta dirección, 403/404 según acceso y 409 por gravedad insuficiente o solicitud activa. |
| `PATCH /notifications/{id}/read` | Marca como leído el aviso del ID. Sin cuerpo. | Destinatario del aviso. | 200 `NotificationResource` con `readAt`; 404 si el aviso no es visible. |

```{=latex}
\normalsize
\end{landscape}
```

##### Comprobación del contrato y operaciones GET

El 29/11/2026, GET de Swagger UI y `/v3/api-docs` devolvieron HTTP 200. El [OpenAPI publicado](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs) se conserva en `docs/api/openapi-tb2.json`. OpenAPI 3.1 expone 25 rutas y 32 operaciones. Frente al contrato conservado en 5.2.3.6, se incorporaron GET y POST de `/api/v1/patients/{patientId}/emergencies`. `EmergenciesController` y el esquema publicado coinciden en el parámetro de ruta y en los códigos 200/201. El recurso incluye `id`, `patientId`, `address`, `raisedAt`, `status`, `simulation` y `dispatchStatus`. La simulación registra una alerta en VitaLink y su respuesta identifica el despacho simulado.

| Método y ruta | Objetivo y parámetros | HTTP | Resultado del 29/11/2026 |
|---|---|---:|---|
| GET `/v3/api-docs` | Descargar contrato, sin parámetros | 200 | VitaLink API 1.0.0, 25 rutas y 32 operaciones. |
| GET `/clinics` | Leer catálogo, sin parámetros | 200 | Tres objetos con `id` y `name`. |
| GET `/doctors` | Leer catálogo y probar el filtro `practiceType=INDEPENDENT` | 200 | Diez elementos sin filtro y arreglo vacío con ese filtro. |
| GET `/medical-registry` | Consultar catálogo ficticio, sin parámetros | 200 | Cinco objetos con `professionalLicense` y `name`. Se reprodujo en Swagger UI. |
| GET `/medical-registry/70001` | Consultar un ID del catálogo ficticio | 200 | Objeto con los campos del catálogo. |
| GET `/users/me` | Comprobar autenticación, sin cabecera de sesión | 401 | Swagger marcó el código como «Undocumented». |
| GET `/alerts`, `/patients`, `/records`, `/notifications` | Comprobar acceso anónimo, sin parámetros ni sesión | 401 | Los cuatro listados rechazaron la consulta sin sesión. |
| GET `/patients/tb2-demo/observations` y `/patients/tb2-demo/emergencies` | Comprobar acceso anónimo con un ID ficticio | 401 | El filtro de sesión bloqueó las consultas antes de resolver el ID. |

Las rutas de API en la tabla se expresan desde `/api/v1`, salvo `/v3/api-docs`. El registro de la ronda anónima se guarda en `docs/api/tb2-public-get-results.json` con las URL exactas y marcas UTC. El contrato publica las respuestas de éxito. Los 401 de IAM y del GET de simulaciones se reprodujeron en Swagger. El panel marcó ambos códigos como «Undocumented» y mostró un carácter de sustitución en «sesión». El inicio de sesión, las altas, las transiciones y las pruebas entre cuentas requieren un entorno autorizado.

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-api-swagger.png}
\caption{Swagger UI cargado con VitaLink API 1.0.0 y operaciones de Care, 29/11/2026.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-api-registry.png}
\caption{GET de catálogo ficticio ejecutado en Swagger UI, HTTP 200, 29/11/2026.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-api-iam.png}
\caption{GET de perfil sin sesión en Swagger UI, HTTP 401, 29/11/2026.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-api-emergencies.png}
\caption{GET de simulaciones en Swagger UI con un identificador ficticio y sin sesión, HTTP 401, 29/11/2026.}
\end{figure}
```

#### 5.2.4.7. Software Deployment Evidence for Sprint Review

| Producto | Enlace final | Verificación pública del 28/11/2026 |
|---|---|---|
| Landing Page | [GitHub Pages](https://codebrokers-vitalink.github.io/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/) | Cargó la portada y permitió cambiar al segmento Familiares. Los botones principales de ambos segmentos abrieron el inicio de sesión común. |
| Frontend Web Application | [Render](https://vitalink-frontend-963x.onrender.com/) | Cargó «Iniciar sesión». Se ejecutaron el registro y el recorrido con los roles médico y familiar, incluida la recarga del panel (E4-03 a E4-05). |
| Backend RESTful API | [Swagger UI](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/swagger-ui/index.html) · [OpenAPI JSON](https://upc-pre-202620-1asi0729-7737-codebrokers.onrender.com/v3/api-docs) | Swagger cargó el contrato VitaLink API 1.0.0 y mostró las rutas de observaciones, notificaciones y catálogo médico. La consulta pública del catálogo devolvió HTTP 200 (E4-02). |

Los accesos desde la landing convergen en la misma pantalla pública. Los paneles por rol se abren después de la autenticación.

##### Disponibilidad del 29/11/2026

| Componente | Resultado de la comprobación | Configuración versionada |
|---|---|---|
| Landing Page | HTTP 200. Se alternaron las audiencias y los CTA abrieron el acceso en Render. | GitHub Pages sirve HTML, CSS y JavaScript. |
| Frontend | HTTP 200 en portada y registro. Los dos dashboards redirigieron al acceso sin sesión. | [Render Static Site](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/blob/603a17b/render.yaml), Angular y reescritura a `index.html`. |
| Backend | La raíz respondió 401. Swagger pasó de 503 inicial a 200 y respondió el GET de catálogo. OpenAPI respondió 200. | [Dockerfile](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/blob/cd9a8e9/Dockerfile) con Java 26 y [Render Blueprint](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/blob/cd9a8e9/render.yaml) con perfil `prod`, health check OpenAPI y validación del esquema JDBC compatible con TiDB. |

GitHub Pages reportó como exitoso el [despliegue 7711732664](https://api.github.com/repos/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Landin_Page/deployments/7711732664/statuses) de la revisión `01adf18`. El HTML publicado coincidió byte a byte con esa revisión. El HTML, el JavaScript principal y el CSS inicial servidos por Render coincidieron por SHA-256 con la compilación local del frontend `603a17b`.

Los paneles administrativos de Render y TiDB quedan por cotejar para identificar la revisión instalada, el estado de las instancias y el esquema remoto. La comprobación de disponibilidad cubrió acceso y navegación. Las cifras promocionales visibles en la Landing Page requieren su propia evidencia de medición.

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-deploy-landing-family.png}
\caption{Landing Page en GitHub Pages con la audiencia Familiares seleccionada, 29/11/2026.}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/tb2-deploy-frontend.png}
\caption{Pantalla pública de acceso de la aplicación Angular en Render, 29/11/2026.}
\end{figure}
```

##### Capturas de referencia del producto

La navegación actual desde la landing se comprobó en un navegador de escritorio a 1280 × 720 px. La matriz responsive de cinco tamaños se conserva en 5.2.3.7. Las figuras de referencia ilustran la [landing móvil](../../assets/landing-responsive-390x844.png) y el [inicio de sesión](../../assets/Frontend_login.png).

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=0.34\linewidth]{assets/landing-responsive-390x844.png}
\caption{Landing Page, vista Médicos a 390 × 844 px (captura de 5.2.3.7).}
\end{figure}
```

```{=latex}
\begin{figure}[H]
\centering
\includegraphics[width=\linewidth]{assets/Frontend_login.png}
\caption{VitaLink, pantalla pública de inicio de sesión (captura de referencia).}
\end{figure}
```

#### 5.2.4.8. Team Collaboration Insights during Sprint

En el Sprint 4 el equipo mantuvo GitFlow en los tres repositorios. La implementación se concentró en el backend y el frontend, y la documentación se repartió en cuatro partes del informe, cada una en su rama y su PR. La matriz relaciona a cada integrante con su tarea, su rama, su PR o commit, quién lo integró y el resultado.

::: {.sprint-collaboration}

| Integrante | Tarea o historia | Rama | Commit / PR | Integró | Resultado |
|---|---|---|---|---|---|
| Yazid Said | S4-T01 a S4-T03 · observaciones, avisos y colegiatura (US-16, US-15, TS-10, US-04) | `feature/observaciones-notificaciones-validacion-medica` | [Backend PR #8](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend/pull/8), commits `7d77b42` y `a99d9a4` | Yazid Said | Merge en `develop` y `main` el 25/11 |
| Yazid Said | S4-T04 · interfaz de observaciones y avisos | `feature/observaciones-notificaciones-validacion-medica` | [Frontend PR #8](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend/pull/8), commit `c47a329` | Yazid Said | Merge en `develop` y `main` el 25/11 |
| Yazid Said | S4-T05 · compatibilidad con TiDB | `develop` | Commit `3184565`, integrado en `main` con `006d93c` | Yazid Said | Observaciones guardadas en Render el 28/11 |
| Yazid Said | S4-T12 y S4-T13 · emergencias y tarjetas (no planificadas) | `develop`, `feature/fix-the-frontend` | Commits `0d25ec5`, `8c3cf6c`, `9cdd703`, `2618483`, `515fb6f` y `0f82626` | Yazid Said | Publicado en `main` el 29/11 |
| Pablo Martinez | S4-T06 y S4-T07 · prueba en Render, implementación y despliegue | `feature/sprint-4-implementation-deployment` | [Report PR #46](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/pull/46) | Pablo Martinez | Merge en `develop` el 28/11 |
| Kirk Quiliano | S4-T08 · requisitos y validación | `feature/tb2-requirements-validation` | [Report PR #44](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/pull/44) | Kirk Quiliano | Merge en `develop` el 26/11 |
| Kirk Quiliano | S4-T09 · arquitectura y servicios | `feature/tb2-architecture-final-review` | [Report PR #45](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/pull/45) | Kirk Quiliano | Merge en `develop` el 26/11 |
| Yazid Said | S4-T10 · enlaces del informe | `feature/fix-links` | Commits del 27/11 y 28/11, integrados con `a1d379a` | Yazid Said | Merge en `develop` y `main` el 28/11 |
| Deiby Vargas | S4-T11 · gestión del Sprint | `feature/sprint-4-management` | PR hacia `develop` del Report | Equipo | Abierto para revisión el 29/11 |

:::

**Aportes por repositorio.** Al cierre del Sprint 4, el historial registra 222 commits en la rama `main` del Report, 45 en el Backend y 40 en el Frontend, con aportes de todos los integrantes a lo largo del proyecto (vista *Insights → Contributors* en «Project Report Collaboration Insights»). En el Sprint 4 la implementación del código recayó en el coordinador y la documentación en los otros tres integrantes, según el reparto de 5.2.4.1.

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth,height=0.8\textheight,keepaspectratio]{assets/sprint4-backend-commits.png}
\caption{Commits del backend en \texttt{develop} entre el 24/11 y el 29/11/2026.}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth,height=0.8\textheight,keepaspectratio]{assets/sprint4-frontend-commits.png}
\caption{Commits del frontend en \texttt{develop} entre el 24/11 y el 29/11/2026.}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.9\linewidth]{assets/sprint4-report-prs.png}
\caption{Pull Requests del informe del Sprint 4, uno por parte del reparto.}
\end{figure}
