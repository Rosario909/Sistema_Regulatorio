# Práctica 1.2: Instalación, Configuración y Uso de Comandos Básicos de Git (Control de Versiones del Proyecto)

El control de versiones es un pilar fundamental en la auditoría y validación de software para la industria farmacéutica (regido por GAMP 5 y FDA 21 CFR Part 11). Permite garantizar la integridad, trazabilidad y atribución del código.

Esta práctica documenta la instalación, configuración y la estrategia de control de versiones implementada durante las **11 semanas** del ciclo de vida del proyecto (del **05 de Mayo de 2026** al **20 de Julio de 2026**), detallando las actividades y roles para cada sprint.

---

## 🛠️ 1. Instalación y Configuración de Identidad

### Instalación de Git
El equipo instaló Git para Windows a través de su instalador oficial en [git-scm.com](https://git-scm.com/). La consola predeterminada seleccionada fue Git Bash para unificar comandos.

### Configuración Global de Identidad
Cada desarrollador ejecutó los siguientes comandos para configurar su firma digital y cumplir con el requisito de "atribución" regulatorio:

```bash
# Definir nombre de usuario para autoría de cambios
git config --global user.name "Desarrollador Farmaceutico"

# Definir correo electrónico del usuario
git config --global user.email "dev.pharma@regulawatch.com"

# Confirmar la configuración local y global de Git
git config --list
```

---

## 💻 2. Ciclo de Vida del Código y Comandos Básicos

El flujo de trabajo técnico involucró comandos esenciales de Git:

1.  **`git init`**: Ejecutado al inicio del proyecto (05 de Mayo de 2026) para inicializar el repositorio local.
2.  **`git status`**: Usado diariamente para verificar qué archivos han sido modificados y están listos para agregarse al área de preparación (Staging Area).
3.  **`git add <archivo>`**: Añade archivos modificados. Se utilizó `git add .` para añadir todos los cambios aprobados.
4.  **`git commit -m "mensaje"`**: Consolida los cambios en el historial de manera local usando mensajes descriptivos estandarizados (Conventional Commits).
5.  **`git log --oneline --graph --all`**: Permite al Scrum Master inspeccionar el historial y el árbol de ramificación del repositorio.

### Archivo de Exclusión `.gitignore`
Para evitar subir dependencias y archivos sensibles, el Scrum Master creó un archivo `.gitignore` en la raíz del proyecto para descartar:
```text
# Entornos virtuales locales
venv/
.venv/
env/

# Caché de archivos compilados de Python
__pycache__/
*.pyc

# Claves secretas de la API de Gemini (Cumplimiento de seguridad)
.env
```

---

## 🚀 3. Control de Versiones por Sprints (Mayo 05 - Julio 20, 2026)

Debido al alcance del proyecto en este lapso de 11 semanas, se implementó un flujo de **Feature Branches por Sprint**, aislando la rama principal (`master`) de los desarrollos activos de cada sprint.

### Flujo de Ramas y Commits por Sprint

#### **Sprint 1: Cimiento del Sistema (05 de Mayo - 22 de Mayo de 2026)**
*   **Rama de desarrollo:** `feature/sprint1-core`
*   **Creación de rama:**
    ```bash
    git checkout -b feature/sprint1-core
    ```
*   **Commits del Dev Team:**
    *   `git commit -m "feat: inicializar entorno Flask y dependencias en requirements.txt"`
    *   `git commit -m "feat: implementar cliente API de Gemini y prompt NOM-059"`
*   **Fusión a master (SM):** Fusionada y etiquetada como la versión `v1.0.0-sprint1` el 22 de mayo de 2026.

#### **Sprint 2: Cumplimiento FDA Part 11 (25 de Mayo - 12 de Junio de 2026)**
*   **Rama de desarrollo:** `feature/sprint2-fda`
*   **Creación de rama:**
    ```bash
    git checkout -b feature/sprint2-fda
    ```
*   **Commits del Dev Team:**
    *   `git commit -m "feat: ampliar prompt del sistema con reglas FDA CFR 21 Part 11"`
    *   `git commit -m "feat: añadir manejo de excepciones try-except en consultas al chatbot"`
*   **Fusión a master (SM):** Fusionada y etiquetada como la versión `v2.0.0-sprint2` el 12 de junio de 2026.

#### **Sprint 3: Interfaz Gráfica (15 de Junio - 03 de Julio de 2026)**
*   **Rama de desarrollo:** `feature/sprint3-ui`
*   **Creación de rama:**
    ```bash
    git checkout -b feature/sprint3-ui
    ```
*   **Commits del Dev Team:**
    *   `git commit -m "feat: maquetar index.html con tarjetas de sector y alertas"`
    *   `git commit -m "feat: aplicar estilos CSS responsivos e interactividad hover"`
*   **Fusión a master (SM):** Fusionada y etiquetada como la versión `v3.0.0-sprint3` el 03 de julio de 2026.

#### **Sprint 4: Integración y Cierre (06 de Julio - 20 de Julio de 2026)**
*   **Rama de desarrollo:** `feature/sprint4-qa`
*   **Creación de rama:**
    ```bash
    git checkout -b feature/sprint4-qa
    ```
*   **Commits del Dev Team:**
    *   `git commit -m "feat: implementar script.js para peticiones de chat asíncronas"`
    *   `git commit -m "test: ejecutar plan de pruebas integrales E2E para versión final"`
*   **Fusión a master (SM):** Fusión y etiquetado final como la versión estable `v4.0.0` el 20 de julio de 2026.

---

## 👥 Responsabilidad de los Roles en la Gestión de Git

*   **Development Team:**
    1.  Crea la rama correspondiente al sprint.
    2.  Codifica las tareas asignadas y realiza commits frecuentes y descriptivos.
    3.  Abre un Pull Request (PR) hacia la rama `master` al terminar el sprint, justificando el cumplimiento de la DoD.
*   **Product Owner:**
    1.  Visualiza el repositorio de Git (GitHub/GitLab) para inspeccionar que los commits contengan las funcionalidades descritas en el backlog.
    2.  Verifica el avance de código antes de liberar pagos o hitos en Jira.
*   **Scrum Master:**
    1.  Administra el repositorio, autoriza las solicitudes de Pull Request (PR) y resuelve conflictos de fusión (merge).
    2.  Realiza el merge formal de cada rama secundaria de sprint a la rama `master` utilizando la consola de comandos:
        ```bash
        git checkout master
        git pull origin master
        git merge feature/sprintX-nombre
        git tag -a vX.0.0-sprintX -m "Liberación del Sprint X"
        git push origin master --tags
        ```

---

## 📊 4. Grafo de Git de las 11 Semanas del Proyecto

El siguiente diagrama Mermaid representa visualmente la evolución del repositorio, la bifurcación de las 4 ramas de desarrollo de cada sprint y sus respectivas fusiones autorizadas a la rama principal `master`:

```mermaid
gitGraph
    commit id: "Initial commit"
    branch feature/sprint1-core
    checkout feature/sprint1-core
    commit id: "feat: setup Flask"
    commit id: "feat: Gemini client NOM-059"
    checkout master
    merge feature/sprint1-core id: "Merge Sprint 1" tag: "v1.0.0-sprint1"
    
    branch feature/sprint2-fda
    checkout feature/sprint2-fda
    commit id: "feat: prompt FDA Part11"
    commit id: "feat: error handling"
    checkout master
    merge feature/sprint2-fda id: "Merge Sprint 2" tag: "v2.0.0-sprint2"
    
    branch feature/sprint3-ui
    checkout feature/sprint3-ui
    commit id: "feat: HTML maquetado"
    commit id: "feat: CSS responsivo"
    checkout master
    merge feature/sprint3-ui id: "Merge Sprint 3" tag: "v3.0.0-sprint3"
    
    branch feature/sprint4-qa
    checkout feature/sprint4-qa
    commit id: "feat: AJAX connection script"
    commit id: "test: E2E validations"
    checkout master
    merge feature/sprint4-qa id: "Merge Sprint 4" tag: "v4.0.0"
```
