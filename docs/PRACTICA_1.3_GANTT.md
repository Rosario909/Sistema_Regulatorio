# Práctica 1.3: Crear un Diagrama de Gantt en Jira y Monitoreo Kanban (Cronograma de 11 Semanas)

Esta práctica describe la estructuración y monitoreo de la línea de tiempo global de **RegulaWatch - Pharma** utilizando el **Timeline/Roadmap (Diagrama de Gantt) en Jira**, el inicio formal de cada Sprint, el monitoreo del tablero Kanban y el desglose de evidencias de desarrollo técnico.

---

## 📅 1. Cronograma del Proyecto (Diagrama de Gantt en Jira)

El **Product Owner** estructuró el cronograma de trabajo en Jira definiendo hitos, dependencias de desarrollo y las fechas críticas del proyecto para abarcar las 11 semanas completas (del **05 de Mayo de 2026** al **20 de Julio de 2026**):

| ID Jira | Tarea / Actividad | Sprint | Responsable | Duración | Fecha Inicio | Fecha Fin | Dependencias |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **REGFAR-1-T1** | Configurar entorno Flask y dependencias | Sprint 1 | Dev 1 | 4 días | 05-May-2026 | 08-May-2026 | Ninguna |
| **REGFAR-1-T2** | Estructurar servidor y endpoints base | Sprint 1 | Dev 2 | 5 días | 08-May-2026 | 14-May-2026 | REGFAR-1-T1 |
| **REGFAR-2-T1** | Diseñar Prompt Sistema para NOM-059 | Sprint 1 | Dev 2 | 6 días | 14-May-2026 | 21-May-2026 | REGFAR-1-T2 |
| **REGFAR-2-T2** | Conectar API de Gemini (google-genai) | Sprint 1 | Dev 1 | 5 días | 15-May-2026 | 21-May-2026 | REGFAR-1-T2 |
| **REGFAR-3-T1** | Expandir Prompt con directrices FDA Part 11 | Sprint 2 | Dev 2 | 7 días | 25-May-2026 | 02-Jun-2026 | REGFAR-2-T1 |
| **REGFAR-3-T2** | Validar prompt y control de restricciones | Sprint 2 | Dev 1 | 5 días | 03-Jun-2026 | 09-Jun-2026 | REGFAR-3-T1 |
| **REGFAR-4-T1** | Programar control de excepciones y try-except | Sprint 2 | Dev 1 | 3 días | 10-Jun-2026 | 12-Jun-2026 | REGFAR-3-T2 |
| **REGFAR-5-T1** | Maquetado HTML responsivo (`index.html`) | Sprint 3 | Dev 1 | 8 días | 15-Jun-2026 | 24-Jun-2026 | REGFAR-4-T1 |
| **REGFAR-6-T1** | Estructurar sección de alertas regulatorias | Sprint 3 | Dev 1 | 4 días | 25-Jun-2026 | 30-Jun-2026 | REGFAR-5-T1 |
| **REGFAR-6-T2** | Diseñar hojas de estilo CSS interactivas | Sprint 3 | Dev 2 | 8 días | 24-Jun-2026 | 03-Jul-2026 | REGFAR-5-T1 |
| **REGFAR-7-T1** | Conectar frontend-backend via JavaScript | Sprint 4 | Dev 1 | 6 días | 06-Jul-2026 | 13-Jul-2026 | REGFAR-6-T2 |
| **REGFAR-7-T2** | Pruebas integrales E2E y afinación final | Sprint 4 | Dev 2 | 5 días | 14-Jul-2026 | 20-Jul-2026 | REGFAR-7-T1 |

### Diagrama de Gantt Interactivo del Proyecto

El siguiente gráfico Gantt muestra de forma visual la distribución cronológica y la secuencialidad de las tareas durante los 4 Sprints:

```mermaid
gantt
    title Cronograma de Gantt - RegulaWatch Pharma (Mayo - Julio 2026)
    dateFormat  YYYY-MM-DD
    axisFormat  %d-%b
    
    section Sprint 1: Core & NOM-059
    Configurar Entorno Flask (T1)       :done,  t1, 2026-05-05, 2026-05-08
    Estructura Servidor Base (T2)       :done,  t2, 2026-05-08, 2026-05-14
    Diseñar Prompt NOM-059 (T3)         :done,  t3, 2026-05-14, 2026-05-21
    Conectar API Gemini (T4)            :done,  t4, 2026-05-15, 2026-05-21

    section Sprint 2: FDA & Errores
    Prompt FDA CFR Part 11 (T5)         :done,  t5, 2026-05-25, 2026-06-02
    Validar Restricciones IA (T6)       :done,  t6, 2026-06-03, 2026-06-09
    Control de Excepciones (T7)         :done,  t7, 2026-06-10, 2026-06-12

    section Sprint 3: UI & Alertas
    Maquetado HTML index.html (T8)      :done,  t8, 2026-06-15, 2026-06-24
    Diseñar Estilos CSS (T9)            :done,  t9, 2026-06-24, 2026-07-03
    Sección Alertas UI (T10)            :done,  t10, 2026-06-25, 2026-06-30

    section Sprint 4: Integración & QA
    Conectar Chat AJAX (T11)            :done,  t11, 2026-07-06, 2026-07-13
    Pruebas Integrales E2E (T12)        :active, t12, 2026-07-14, 2026-07-20
```

---

## 🚀 2. Gestión y Monitoreo del Kanban por Sprints (Scrum Master)

El **Scrum Master** administró el avance diario a través de transiciones en el tablero **Kanban**. A continuación se documenta el comportamiento de las tarjetas en tres hitos clave del proyecto:

1.  **Inicio del Proyecto (05 de Mayo de 2026):**
    *   El SM inicia el Sprint 1. Las tareas `REGFAR-1-T1`, `REGFAR-1-T2`, `REGFAR-2-T1` y `REGFAR-2-T2` se colocan en la columna **"Por Hacer" (To Do)**. Las demás tareas de los Sprints 2, 3 y 4 se mantienen en el Backlog General del proyecto.
2.  **Mitad de Proyecto (17 de Junio de 2026):**
    *   Los Sprints 1 y 2 están completados. Sus tareas asociadas se encuentran en la columna **"Listo" (Done)**.
    *   El Sprint 3 está activo. La tarea `REGFAR-5-T1` (Maquetado HTML) se encuentra **"En Curso" (In Progress)**, mientras que las tareas de alertas y estilos CSS se encuentran en **"Por Hacer" (To Do)**.
3.  **Cierre del Proyecto (20 de Julio de 2026):**
    *   El SM realiza la Sprint Review del Sprint 4. Tras la validación exitosa del PO, todas las tareas asociadas del proyecto son movidas a **"Listo" (Done)** y el Sprint 4 es cerrado formalmente en Jira.

---

## 🛠️ 3. Evidencias de Desarrollo del Equipo (Development Team)

El **Development Team** recopiló evidencias técnicas de las entregas integradas durante el ciclo del proyecto:

### Evidencia A: Servidor Flask y Cliente API Integrado (`app.py`)
Implementación del código del servidor backend configurando la biblioteca `google.genai` para conectarse con Gemini 2.5 Flash, e integrando el prompt especializado de cumplimiento farmacéutico y control de errores:

```python
# app.py - Evidencia de Integración Backend (Sprints 1 y 2)
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google.genai import Client
import os

load_dotenv()

app = Flask(__name__)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Inicialización de cliente con el nuevo SDK oficial de Google GenAI
client = Client(api_key=GOOGLE_API_KEY)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        mensaje_usuario = data.get('message')

        if not mensaje_usuario:
            return jsonify({"reply": "Por favor, escribe una pregunta válida."})

        # Ingeniería de Prompts enfocada en NOM-059 COFEPRIS y FDA CFR 21 Part 11
        prompt = f"""
        Eres un asistente virtual especializado en cumplimiento regulatorio para la industria farmacéutica.
        
        Tus respuestas deben:
        - Explicar detalladamente normativas farmacéuticas (como la NOM-059-SSA1-2015 mexicana y la FDA 21 CFR Part 11 de EE. UU.).
        - Mencionar buenas prácticas de manufactura (GMP), almacenamiento y documentación de software.
        - Explicar la trazabilidad digital, registros electrónicos y firmas electrónicas (Audit Trails).
        - Responder de forma estructurada, clara y con tono profesional en español.
        
        Restricción: Si el usuario te pregunta por recetas, diagnósticos médicos o temas ajenos al cumplimiento regulatorio del software y procesos farmacéuticos, indica amablemente que tu rol se enfoca únicamente en el cumplimiento normativo industrial.
        
        Usuario:
        {mensaje_usuario}
        """

        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )

        return jsonify({
            "reply": response.text
        })

    except Exception as e:
        # Control de excepciones robusto para evitar caídas del servidor
        print(f"Error detectado en servidor: {e}")
        return jsonify({
            "reply": f"Error temporal de comunicación con el motor de IA. Intente más tarde. Detalles: {str(e)}"
        })

if __name__ == '__main__':
    app.run(debug=True)
```

### Evidencia B: Portal de Alertas Regulatorias (`templates/index.html`)
Diseño de la estructura visual del portal que categoriza las alertas regulatorias mediante clases de colores de criticidad:

```html
<!-- index.html - Evidencia del maquetado del Portal de Alertas (Sprint 3) -->
<section class="alerts" id="alertas">
    <h2>Alertas Regulatorias de la Planta</h2>

    <!-- Alerta de Severidad Alta (Roja) -->
    <div class="alert-card red">
        <strong>CRÍTICA (COFEPRIS NOM-059):</strong> Nueva directiva para validación de firmas y registros de sistemas automatizados de empaque.
    </div>

    <!-- Alerta de Severidad Media (Amarilla) -->
    <div class="alert-card yellow">
        <strong>ADVERTENCIA (FDA CFR Part 11):</strong> Actualización de lineamientos de almacenamiento seguro y copias de seguridad de historiales en nube.
    </div>

    <!-- Alerta Informativa (Verde) -->
    <div class="alert-card green">
        <strong>INFORMATIVA (Buenas Prácticas):</strong> Aprobada auditoría interna del sistema de climatización del Laboratorio Central de Control.
    </div>
</section>
```
