import google.generativeai as genai
import os
from dotenv import load_dotenv
import json

load_dotenv()

genai.configure(api_key=os.getenv("GENAI_API_KEY"))

def analizar_texto(texto):
    nombre_modelo = "gemini-2.5-flash"

    try:
        model = genai.GenerativeModel(
            model_name=nombre_modelo,
            generation_config={"response_mime_type": "application/json"}
        )
    except:
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            generation_config={"response_mime_type": "application/json"}
        )

    prompt = f"""
    Actúa como un psicólogo experto. Analiza: "{texto}"

    Responde ESTRICTAMENTE con este JSON:
    {{
      "mensaje_chat": "Respuesta empática y breve",
      "emocion_principal": "La emoción detectada",
      "nivel_estres": Numero 1-10,
      "preocupaciones": "Resumen del problema",
      "recomendacion": "Consejo accionable"
    }}
    """

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return json.dumps({
            "mensaje_chat": "Error de conexión con la IA. Intenta de nuevo.",
            "emocion_principal": "Error",
            "nivel_estres": 0,
            "preocupaciones": str(e),
            "recomendacion": "Verifica tu API Key"
        })