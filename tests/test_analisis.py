
import pandas as pd
import pytest

from io import BytesIO
from openpyxl import load_workbook

from modules.analisis import (
    analizar_estudiantes,
    obtener_resumen,
    promedio_por_curso
)

from modules.reportes import generar_reporte_excel
from modules.inteligencia import construir_prompt


@pytest.fixture
def datos_prueba():

    return pd.DataFrame({
        "Estudiante": ["Alumno 1", "Alumno 2"],
        "Matematica": [16, 8],
        "Comunicacion": [14, 10],
        "Ciencia": [18, 9],
        "Ingles": [12, 9]
    })


# Prueba 1: Calculo de promedios
def test_calculo_promedio(datos_prueba):

    resultado = analizar_estudiantes(datos_prueba)

    assert resultado.iloc[0]["Promedio"] == 15
    assert resultado.iloc[1]["Promedio"] == 9


# Prueba 2: Clasificacion academica
def test_estado_academico(datos_prueba):

    resultado = analizar_estudiantes(datos_prueba)

    assert resultado.iloc[0]["Estado"] == "Aprobado"
    assert resultado.iloc[1]["Estado"] == "En riesgo"


# Prueba 3: Indicadores generales
def test_resumen(datos_prueba):

    resultado = analizar_estudiantes(datos_prueba)
    resumen = obtener_resumen(resultado)

    assert resumen["total"] == 2
    assert resumen["aprobados"] == 1
    assert resumen["en_riesgo"] == 1
    assert resumen["promedio_general"] == 12


# Prueba 4: Promedio por curso
def test_promedio_curso(datos_prueba):

    resultado = analizar_estudiantes(datos_prueba)
    cursos = promedio_por_curso(resultado)

    assert cursos["Matematica"] == 12
    assert cursos["Comunicacion"] == 12
    assert cursos["Ciencia"] == 13.5
    assert cursos["Ingles"] == 10.5


# Prueba 5: Validacion de notas incorrectas
def test_notas_invalidas(datos_prueba):

    datos_prueba.loc[0, "Matematica"] = 25

    with pytest.raises(ValueError):
        analizar_estudiantes(datos_prueba)


# Prueba 6: Validacion de columnas
def test_columnas_faltantes(datos_prueba):

    datos_prueba = datos_prueba.drop(
        columns=["Matematica"]
    )

    with pytest.raises(ValueError):
        analizar_estudiantes(datos_prueba)


# Prueba 7: Validacion de archivos vacios
def test_datos_vacios(datos_prueba):

    datos_vacios = datos_prueba.iloc[0:0]

    with pytest.raises(ValueError):
        analizar_estudiantes(datos_vacios)


# Prueba 8: Generacion de reporte Excel
def test_reporte_excel(datos_prueba):

    resultado = analizar_estudiantes(datos_prueba)

    archivo = generar_reporte_excel(resultado)

    libro = load_workbook(BytesIO(archivo))

    assert libro.sheetnames == [
        "Resumen",
        "Estudiantes",
        "En riesgo"
    ]

    assert libro["Estudiantes"].max_row == 3
    assert libro["En riesgo"].max_row == 2


# Prueba 9: Construccion del prompt de IA
def test_prompt_ia(datos_prueba):

    resultado = analizar_estudiantes(datos_prueba)

    prompt = construir_prompt(resultado)

    assert "Total de estudiantes: 2" in prompt
    assert "Estudiantes en riesgo: 1" in prompt
    assert "Promedio general: 12" in prompt
    assert "Alumno 1" not in prompt
    assert "Alumno 2" not in prompt


# Prueba 10: Validacion de datos de ejemplo
def test_datos_ejemplo():

    datos = pd.read_csv("data/estudiantes.csv")

    resultado = analizar_estudiantes(datos)
    resumen = obtener_resumen(resultado)

    assert resumen["total"] == 20
    assert resumen["aprobados"] == 15
    assert resumen["en_riesgo"] == 5
    assert resumen["promedio_general"] == 14.19
