
import os
from openai import OpenAI
from google import genai
from dotenv import load_dotenv

from modules.analisis import (
    obtener_resumen,
    promedio_por_curso
)

load_dotenv()


def construir_prompt(estudiantes):

    resumen = obtener_resumen(estudiantes)
    cursos = promedio_por_curso(estudiantes)

    return f"""
    Actua como un especialista en educacion y
    analisis del rendimiento academico.

    Analiza los siguientes datos:

    Total de estudiantes: {resumen['total']}
    Estudiantes aprobados: {resumen['aprobados']}
    Estudiantes en riesgo: {resumen['en_riesgo']}
    Promedio general: {resumen['promedio_general']}

    Promedios por curso:
    {cursos.to_string()}

    La escala de calificacion es de 0 a 20.
    La nota minima aprobatoria es 11.

    Genera un informe con la siguiente estructura:

    1. Diagnostico del rendimiento academico.
    2. Cursos que requieren mayor refuerzo.
    3. Cinco recomendaciones para los docentes.
    4. Estrategias de apoyo para estudiantes en riesgo.
    5. Plan de mejora academica de cuatro semanas.
    6. Conclusion general.

    Responde en español.
    Utiliza titulos Markdown.
    Emplea un lenguaje claro y profesional.
    No inventes datos ni diagnosticos psicologicos.
    Basa las recomendaciones en los datos proporcionados.
    """


def generar_recomendaciones(estudiantes):

    proveedor = os.getenv(
        "AI_PROVIDER", "gemini"
    ).lower().strip()

    prompt = construir_prompt(estudiantes)

    # Inteligencia artificial de Google Gemini
    if proveedor == "gemini":

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Falta la clave API de Gemini.")

        cliente = genai.Client(api_key=api_key)

        respuesta = cliente.models.generate_content(
            model=os.getenv(
                "GEMINI_MODEL", "gemini-3.5-flash-lite"
            ),
            contents=prompt
        )

        return respuesta.text

    # Inteligencia artificial de OpenAI
    elif proveedor == "openai":

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("Falta la clave API de OpenAI.")

        cliente = OpenAI(api_key=api_key)

        respuesta = cliente.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "Eres un especialista en educacion."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=1800
        )

        return respuesta.choices[0].message.content

    else:
        raise ValueError("Proveedor de IA no compatible.")
