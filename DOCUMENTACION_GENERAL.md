# RegulaWatch - Pharma: Asistente de Cumplimiento Regulatorio Farmacéutico

Bienvenido a la documentación oficial del proyecto **RegulaWatch - Pharma**. Este proyecto ha sido desarrollado como una solución práctica y tecnológica a un problema crítico de cumplimiento regulatorio en la industria farmacéutica.

---

## 📋 Introducción y Problema de la Industria Farmacéutica

En el sector farmacéutico, el cumplimiento de las normativas de salud y calidad es de carácter obligatorio y sumamente riguroso. Los laboratorios y plantas de producción se enfrentan constantemente al reto de interpretar y cumplir con estándares internacionales y locales:
1. **NOM-059-SSA1-2015 (COFEPRIS - México):** Buenas Prácticas de Fabricación de Medicamentos.
2. **FDA 21 CFR Part 11 (EE. UU.):** Regulación sobre registros electrónicos y firmas electrónicas.
3. **Guías de la EMA (Europa):** Control de calidad y farmacovigilancia.

**El Problema:** La interpretación incorrecta de estas normas durante los procesos de fabricación, control de calidad, almacenamiento o auditorías internas suele provocar desvíos de calidad, retiros de lotes del mercado (recalls) y costosas sanciones económicas por parte de agencias regulatorias. Los oficiales de calidad y regulatorio pierden valioso tiempo buscando en manuales físicos o PDF de cientos de páginas.

**La Solución (RegulaWatch - Pharma):** Un asistente inteligente virtual en tiempo real (Chatbot con IA) integrado en una aplicación web interactiva (Flask) que utiliza el modelo de lenguaje **Gemini 2.5 Flash** (a través de la API oficial `google-genai`). Permite a auditores de calidad y técnicos farmacéuticos realizar consultas precisas en segundos sobre normativas, obteniendo respuestas claras, contextualizadas y fundamentadas.

---

## 📅 Cronograma y Distribución del Proyecto (11 Semanas)

Para asegurar la robustez del desarrollo, las pruebas y la validación regulatoria, el proyecto se distribuye a lo largo de **11 semanas** (del **05 de Mayo de 2026** al **20 de Julio de 2026**), organizado en **4 Sprints** secuenciales:

*   **Sprint 1: Cimiento del Sistema y Motor IA NOM-059 (05 al 22 de Mayo de 2026)**
    *   Configuración de Flask, dependencias básicas y diseño inicial de la base de conocimiento y prompts de IA enfocados en la NOM-059 de COFEPRIS.
*   **Sprint 2: Cumplimiento FDA Part 11 e Historial de Auditoría (25 de Mayo al 12 de Junio de 2026)**
    *   Ampliación regulatoria a la norma estadounidense FDA 21 CFR Part 11. Creación de la lógica de seguridad y prompts de control de firmas y registros electrónicos.
*   **Sprint 3: Interfaz Gráfica Avanzada y Alertas Dinámicas (15 de Junio al 03 de Julio de 2026)**
    *   Desarrollo de la UI responsiva y aséptica, maquetado del panel con código de colores para alertas de cumplimiento e integración visual con el chat de IA.
*   **Sprint 4: Integración Completa, Pruebas E2E y Liberación (06 al 20 de Julio de 2026)**
    *   Pruebas integrales de funcionamiento, validación final con casos de uso reales de auditoría farmacéutica y entrega de la versión estable (v4.0.0).

---

## 🛠️ Arquitectura y Stack Tecnológico

El proyecto está diseñado bajo un esquema moderno y ligero:
- **Backend:** Python con [Flask](file:///c:/Users/marin/OneDrive/Escritorio/Cumplimiento_Regulatorio/app.py) para el servidor web y manejo de peticiones REST API.
- **Inteligencia Artificial:** SDK oficial de Google GenAI (`google-genai`), consumiendo el modelo `gemini-2.5-flash` con un prompt especializado de sistema.
- **Frontend:** HTML5 semántico e interactivo junto con estilos CSS3 modernos con diseño adaptativo y paleta de colores corporativa (azul/gris aséptico industrial).
- **Control de Versiones y Metodología:** Git para el control del código y Scrum a través de Jira para la gestión ágil del proyecto.

---

## 📂 Índice de Prácticas Académicas

La documentación está organizada conforme a las actividades requeridas por la rúbrica de evaluación:

### 📖 [Práctica 1.1: SCRUM - Epics, Stories y Tasks en Jira](file:///c:/Users/marin/OneDrive/Escritorio/Cumplimiento_Regulatorio/docs/PRACTICA_1.1_SCRUM.md)
*Definición de la estructura de desarrollo ágil en Jira:*
- Gestión del backlog por el **Product Owner**.
- Épicas, Historias y Tareas estructuradas a lo largo de los 4 Sprints por el **Scrum Master**.
- Planificación de Sprints por el **Development Team**.
- Bitácora de reuniones de seguimiento (Daily Scrum) con fechas reales correspondientes a los 4 Sprints.

### 💻 [Práctica 1.2: Instalación, Configuración y Comandos de Git](file:///c:/Users/marin/OneDrive/Escritorio/Cumplimiento_Regulatorio/docs/PRACTICA_1.2_GIT.md)
*Control de versiones durante el desarrollo:*
- Comandos básicos y configuración inicial de Git.
- Flujo de ramas por cada Sprint (`feature/sprint1-core`, `feature/sprint2-fda`, etc.).
- Commits detallados del **Development Team**.
- Roles de revisión y merge a la rama `master` por el **Scrum Master** e inspección de repositorio por el **Product Owner**.
- Grafo completo de ramas y versiones en Mermaid.

### 📅 [Práctica 1.3: Diagrama de Gantt y Monitoreo en Jira](file:///c:/Users/marin/OneDrive/Escritorio/Cumplimiento_Regulatorio/docs/PRACTICA_1.3_GANTT.md)
*Cronograma detallado y evidencias:*
- Línea de tiempo y Diagrama de Gantt creados en Jira por el **Product Owner** (Mayo - Julio de 2026).
- Inicio de sprints y administración de tableros Kanban por el **Scrum Master**.
- Evidencias detalladas del trabajo realizado (código backend, prompts e interfaz frontend) por el **Development Team**.
