
# EduReport AI

## Descripción del proyecto

EduReport AI es un sistema web inteligente desarrollado
para automatizar el análisis del rendimiento académico
de los estudiantes, identificar situaciones de riesgo
y generar reportes y recomendaciones educativas
mediante inteligencia artificial.

## Objetivo

Facilitar el seguimiento académico mediante el
procesamiento automatizado de calificaciones,
la visualización de indicadores y la generación
de recomendaciones para los docentes.

## Funcionalidades

- Carga de archivos CSV y Excel.
- Cálculo automático de promedios.
- Clasificación del rendimiento académico.
- Identificación de estudiantes en riesgo.
- Dashboard con gráficos interactivos.
- Generación de recomendaciones mediante IA.
- Exportación de reportes Excel y CSV.
- Pruebas automatizadas.
- Ejecución mediante Docker.
- Integración continua con GitHub Actions.

## Tecnologías utilizadas

- Python 3.13
- Streamlit
- Pandas
- Plotly
- OpenPyXL
- Google Gemini API
- OpenAI API (proveedor alternativo)
- Pytest
- Docker y Docker Compose
- Git y GitHub Actions

## Arquitectura del proyecto

El sistema utiliza una arquitectura modular que
separa la interfaz, el procesamiento de datos,
la inteligencia artificial y la generación de reportes.

    EduReport-AI/
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    ├── .streamlit/
    │   └── config.toml
    ├── data/
    │   └── estudiantes.csv
    ├── modules/
    │   ├── __init__.py
    │   ├── analisis.py
    │   ├── inteligencia.py
    │   └── reportes.py
    ├── tests/
    │   └── test_analisis.py
    ├── .env.example
    ├── .gitignore
    ├── .dockerignore
    ├── app.py
    ├── Dockerfile
    ├── docker-compose.yml
    ├── requirements.txt
    └── README.md

## Instalación local

Clonar el repositorio:

    git clone https://github.com/alex55624/EduReport-AI.git
    cd EduReport-AI

Crear el entorno virtual:

    python -m venv .venv

Activar el entorno virtual en Windows PowerShell:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
    .\.venv\Scripts\Activate.ps1

Instalar las dependencias:

    python -m pip install -r requirements.txt

## Configuración de inteligencia artificial

Crear el archivo de configuración:

    Copy-Item .env.example .env

Completar las variables del archivo .env:

    OPENAI_API_KEY=
    GEMINI_API_KEY=
    AI_PROVIDER=gemini
    GEMINI_MODEL=gemini-3.5-flash-lite

El sistema permite utilizar Gemini u OpenAI.
Para utilizar OpenAI se debe cambiar AI_PROVIDER
a openai y disponer de una clave válida con saldo.

Las claves API son privadas y no deben publicarse
en el repositorio.

## Ejecución local

    python -m streamlit run app.py

Abrir en el navegador:

    http://localhost:8501

## Ejecución con Docker

    docker compose up --build -d

Verificar el estado del contenedor:

    docker compose ps

Detener el contenedor:

    docker compose down

## Pruebas automatizadas

    python -m pytest -v

Se incluyen diez pruebas para verificar el análisis
de calificaciones, las validaciones de datos,
la generación de reportes y la construcción
del prompt de inteligencia artificial.

## Integración continua

GitHub Actions ejecuta automáticamente las pruebas,
valida Docker Compose y construye la imagen Docker
cuando se realizan cambios en la rama principal.

## Resultados del prototipo

Se utilizaron datos ficticios de 20 estudiantes.

- Estudiantes evaluados: 20
- Estudiantes aprobados: 15
- Estudiantes en riesgo: 5
- Promedio general: 14.19
- Porcentaje de aprobación: 75%
- Porcentaje en riesgo: 25%

## Seguridad y privacidad

El sistema utiliza variables de entorno para proteger
las claves API. La inteligencia artificial recibe
indicadores académicos generales y no los nombres
de los estudiantes.

## Contexto académico

Proyecto universitario desarrollado para la
Universidad Tecnológica del Perú (UTP).

EduReport AI - 2026.
