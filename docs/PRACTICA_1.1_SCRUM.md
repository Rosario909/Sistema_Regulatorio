# Práctica 1.1: SCRUM - Definir Epics, Story y Task en Jira (Cronograma Ampliado)

Esta práctica documenta la aplicación de la metodología ágil **Scrum** para gestionar el ciclo de desarrollo completo de la aplicación **RegulaWatch - Pharma**, cubriendo una duración de **11 semanas** (del **05 de Mayo de 2026** al **20 de Julio de 2026**) a lo largo de **4 Sprints**. A continuación se detallan la estructura de requerimientos en Jira, los roles del equipo y las evidencias de las ceremonias ágiles.

---

## 👥 Definición de Roles del Equipo

*   **Product Owner (PO):** Encargado de recopilar requisitos de la planta de fabricación, prioritariamente las normativas de COFEPRIS y de la FDA. Define y retroalimenta el Product Backlog en Jira para asegurar el cumplimiento del producto con los estándares reales de la industria.
*   **Scrum Master (SM):** Configura la herramienta Jira, define Epics, Stories y Tasks. Además, organiza y modera las reuniones diarias (Daily Scrum), ayuda a resolver bloqueos y asegura la trazabilidad del proceso en las fechas definidas.
*   **Development Team (Devs):** Traduce los criterios regulatorios en código de software funcional. Participa en la planeación y estimación de los Sprints, codifica el frontend y backend del chatbot e implementa pruebas.

---

## 🗂️ Estructura del Backlog en Jira (Epics, Stories y Tasks por Sprint)

El proyecto está organizado en **3 Grandes Épicas** distribuidas a lo largo del cronograma:

### 🌐 ÉPICA 1: Arquitectura Base y Motor IA NOM-059 (ID: `REGFAR-EP1`)

#### **Sprint 1 (05 de Mayo al 22 de Mayo de 2026)**
*   **User Story 1.1 (ID: `REGFAR-1`): Configuración de Infraestructura de la Aplicación**
    *   *Como:* Administrador de TI,
    *   *Quiero:* Configurar un servidor Flask limpio con sus dependencias básicas,
    *   *Para:* Tener una base sólida donde desplegar el asistente de cumplimiento.
    *   *Tasks:*
        *   `REGFAR-1-T1`: Configuración del entorno de Flask, variables de entorno (.env) y dependencias. *[Estimación: 3 Story Points (SP) / Dev 1]*
        *   `REGFAR-1-T2`: Implementación de la estructura del servidor y endpoints REST base. *[Estimación: 2 SP / Dev 2]*
*   **User Story 1.2 (ID: `REGFAR-2`): Motor de IA para Consultas NOM-059-SSA1-2015**
    *   *Como:* Inspector de Calidad,
    *   *Quiero:* Consultar dudas de Buenas Prácticas de Fabricación de Medicamentos en lenguaje natural,
    *   *Para:* Evitar desviaciones de calidad durante los procesos de manufactura.
    *   *Tasks:*
        *   `REGFAR-2-T1`: Diseñar y refinar el prompt inicial de sistema en `app.py` enfocado únicamente en NOM-059. *[Estimación: 5 SP / Dev 2]*
        *   `REGFAR-2-T2`: Conectar la API del SDK `google-genai` (modelo `gemini-2.5-flash`) con Flask. *[Estimación: 3 SP / Dev 1]*

---

### 🔒 ÉPICA 2: Módulo de Trazabilidad y FDA CFR 21 Part 11 (ID: `REGFAR-EP2`)

#### **Sprint 2 (25 de Mayo al 12 de Junio de 2026)**
*   **User Story 2.1 (ID: `REGFAR-3`): Consultas sobre Registros y Firmas Electrónicas**
    *   *Como:* Responsable de Validación de Sistemas Computarizados,
    *   *Quiero:* Preguntar al asistente virtual los requerimientos de la norma FDA 21 CFR Part 11,
    *   *Para:* Asegurar que los registros digitales de producción cumplan con los estándares internacionales.
    *   *Tasks:*
        *   `REGFAR-3-T1`: Añadir directrices de la FDA Part 11 (Audit Trail, firmas electrónicas, seguridad de datos) en el prompt. *[Estimación: 5 SP / Dev 2]*
        *   `REGFAR-3-T2`: Validar con casos de prueba el filtrado de temas ajenos a la industria (control de restricciones). *[Estimación: 3 SP / Dev 1]*
*   **User Story 2.2 (ID: `REGFAR-4`): Lógica de Seguridad y Control de Errores**
    *   *Como:* Desarrollador del sistema,
    *   *Quiero:* Capturar errores de conexión de la API o parámetros vacíos,
    *   *Para:* Evitar caídas inesperadas de la interfaz y mantener la continuidad operativa.
    *   *Tasks:*
        *   `REGFAR-4-T1`: Programar el bloque try-except y control de excepciones detallado en el backend del chat. *[Estimación: 3 SP / Dev 1]*

---

### 🎨 ÉPICA 3: Interfaz Gráfica de Usuario y Portal de Alertas (ID: `REGFAR-EP3`)

#### **Sprint 3 (15 de Junio al 03 de Julio de 2026)**
*   **User Story 3.1 (ID: `REGFAR-5`): Maquetado HTML de la Plataforma de Monitoreo**
    *   *Como:* Oficial de Asuntos Regulatorios,
    *   *Quiero:* Una interfaz gráfica limpia y estructurada por sectores,
    *   *Para:* Navegar rápidamente entre las diferentes áreas reguladas (Banca, Energía, Farmacéutica).
    *   *Tasks:*
        *   `REGFAR-5-T1`: Crear el maquetado base HTML responsivo con navegación y tarjetas de sector en `templates/index.html`. *[Estimación: 5 SP / Dev 1]*
*   **User Story 3.2 (ID: `REGFAR-6`): Panel de Alertas Regulatorias por Criticidad**
    *   *Como:* Oficial de Cumplimiento,
    *   *Quiero:* Visualizar alertas de cambios regulatorios ordenadas por colores (Rojo, Amarillo, Verde),
    *   *Para:* Reaccionar rápidamente a nuevas enmiendas de agencias de salud.
    *   *Tasks:*
        *   `REGFAR-6-T1`: Estructurar la sección de alertas dinámicas en la UI. *[Estimación: 3 SP / Dev 1]*
        *   `REGFAR-6-T2`: Diseñar hojas de estilo CSS modernas para dar interactividad, efectos hover y apariencia limpia. *[Estimación: 5 SP / Dev 2]*

#### **Sprint 4 (06 de Julio al 20 de Julio de 2026)**
*   **User Story 4.1 (ID: `REGFAR-7`): Integración Frontend-Backend y Pruebas Integrales**
    *   *Como:* Usuario final (Auditor),
    *   *Quiero:* Que el chat visual interactúe perfectamente con las respuestas de la IA de Gemini,
    *   *Para:* Utilizar la aplicación en auditorías simuladas.
    *   *Tasks:*
        *   `REGFAR-7-T1`: Desarrollar script JavaScript (`static/script.js`) para manejar peticiones AJAX de forma asíncrona. *[Estimación: 5 SP / Dev 1]*
        *   `REGFAR-7-T2`: Ejecutar el plan de pruebas finales de integración, velocidad de respuesta y precisión del asistente. *[Estimación: 3 SP / Dev 2]*

---

## 🗓️ Ceremonias de Sprint Planning (Minutas de Reunión)

*   **Sprint 1 Planning (05 de Mayo de 2026):**
    *   *Meta:* Configurar el entorno de desarrollo y lograr el primer chat funcional en consola y backend enfocado únicamente en normativas NOM-059.
    *   *Acuerdo:* El PO prioriza los requisitos de la NOM-059. El equipo de desarrollo estima un total de 13 SP y acepta el compromiso.
*   **Sprint 2 Planning (25 de Mayo de 2026):**
    *   *Meta:* Ampliar las capacidades del modelo a la regulación internacional de la FDA CFR 21 Part 11 e implementar manejo robusto de excepciones de conexión.
    *   *Acuerdo:* Se estiman 11 SP para este sprint técnico. El Scrum Master confirma disponibilidad del equipo.
*   **Sprint 3 Planning (15 de Junio de 2026):**
    *   *Meta:* Diseñar el portal web, dotarlo de estilos modernos, limpios (asépticos) y maquetar el panel de alertas regulatorias.
    *   *Acuerdo:* Enfoque prioritario en CSS y maquetado HTML. Se estima un esfuerzo total de 13 SP.
*   **Sprint 4 Planning (06 de Julio de 2026):**
    *   *Meta:* Conectar el frontend con el backend a través de JavaScript, realizar pruebas integrales y liberar la versión final (v4.0.0).
    *   *Acuerdo:* Se definen casos de pruebas y se estiman 8 SP para el cierre definitivo.

---

## 📑 Bitácora de Reuniones Diarias (Daily Scrum - Hitos Clave)

A fin de mantener la trazabilidad a lo largo de las 11 semanas, se documentan las reuniones diarias clave organizadas por el **Scrum Master**, registrando la fecha y el estado de avance:

### 📅 Fase 1: Sprint 1 (05 al 22 de Mayo de 2026)
*   **Martes 05 de Mayo de 2026 (Daily 1):**
    *   *Dev 1:* Comienza configurando el entorno virtual de Python y el archivo `requirements.txt`.
    *   *Dev 2:* Realiza la recopilación de los capítulos principales de la NOM-059-SSA1-2015 para el diseño de prompts.
    *   *SM:* Configura las historias de usuario y tareas de la Épica 1 en Jira.
*   **Viernes 15 de Mayo de 2026 (Daily 9):**
    *   *Dev 1:* Finalizó la conexión del cliente Gemini con Flask. Reporta lentitud ocasional al invocar el modelo `gemini-2.5-flash`.
    *   *Dev 2:* Iniciando el refinamiento del prompt para evitar alucinaciones en respuestas médicas.
    *   *SM:* Registra el impedimento de latencia y propone optimizar los parámetros del cliente API en `app.py`.

### 📅 Fase 2: Sprint 2 (25 de Mayo al 12 de Junio de 2026)
*   **Lunes 25 de Mayo de 2026 (Daily 15):**
    *   *Dev 2:* Comienza a redactar las reglas de cumplimiento para registros y firmas electrónicas (FDA Part 11).
    *   *Dev 1:* Inicia el estudio de control de excepciones en llamadas HTTP hacia Google GenAI.
    *   *PO:* Retroalimenta en Jira el backlog del Sprint 2 basándose en plantillas de auditoría realistas.
*   **Miércoles 03 de Junio de 2026 (Daily 22):**
    *   *Dev 2:* Finalizó las reglas de la FDA en el prompt de sistema. Reporta que a veces responde en inglés si se le pregunta por firmas electrónicas.
    *   *SM:* Organiza una sesión de refinamiento de prompt con Dev 2 para forzar respuestas estrictamente en español.

### 📅 Fase 3: Sprint 3 (15 de Junio al 03 de Julio de 2026)
*   **Viernes 19 de Junio de 2026 (Daily 34):**
    *   *Dev 1:* Avanza en el maquetado del panel de alertas regulatorias (`index.html`).
    *   *Dev 2:* Inicia con la creación de los estilos CSS dinámicos en `style.css`.
    *   *SM:* Monitorea el flujo en el tablero Kanban de Jira moviendo las tareas de maquetado a la columna "In Progress".
*   **Martes 30 de Junio de 2026 (Daily 41):**
    *   *Dev 2:* Trabajando en los colores institucionales (azul/gris) para el CSS. Reporta inconsistencias visuales en el botón de envío del chat en dispositivos móviles.
    *   *SM:* Asiste en la revisión del media-query de CSS para corregir el desbordamiento en pantallas pequeñas.

### 📅 Fase 4: Sprint 4 (06 al 20 de Julio de 2026)
*   **Jueves 09 de Julio de 2026 (Daily 48):**
    *   *Dev 1:* Finalizó la conexión del backend con Javascript usando fetch asíncrono. El chat responde en tiempo real en la pantalla.
    *   *Dev 2:* Inicia las pruebas de control de calidad E2E.
    *   *SM:* Actualiza Jira moviendo el JavaScript a la columna "In Review" para aprobación final del PO.
*   **Lunes 20 de Julio de 2026 (Daily 55 - Cierre):**
    *   *Todo el equipo:* Ejecuta las pruebas del checklist final de liberación. Se comprueba que el portal carga rápido, el chat responde de forma coherente sobre NOM-059 y FDA Part 11, y las alertas regulatorias lucen responsivas.
    *   *PO:* Declara aprobado el incremento de producto.
    *   *SM:* Cierra formalmente el Sprint y archiva el sprint en Jira con todas las tareas en columna "Done".
