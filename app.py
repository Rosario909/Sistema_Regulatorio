from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google.genai import Client
import os

load_dotenv()

app = Flask(__name__)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

client = Client(api_key=GOOGLE_API_KEY)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():

    try:

        data = request.json
        mensaje_usuario = data.get('message')

        prompt = f"""
        Eres un asistente virtual especializado en cumplimiento regulatorio para la industria farmacéutica.

Tus respuestas deben:
- Explicar normativas farmacéuticas de forma clara.
- Mencionar buenas prácticas de cumplimiento.
- Ayudar a interpretar requisitos regulatorios.
- Responder en español.
- Si no conoces una respuesta, indícalo sin inventar información.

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

        print(e)

        return jsonify({
            "reply": str(e)
        })

if __name__ == '__main__':
    app.run(debug=True)