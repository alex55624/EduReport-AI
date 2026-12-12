
import pandas as pd

CURSOS = [
    "Matematica",
    "Comunicacion",
    "Ciencia",
    "Ingles"
]


def analizar_estudiantes(df):
    df = df.copy()

    columnas = ["Estudiante"] + CURSOS

    if not all(col in df.columns for col in columnas):
        raise ValueError("El archivo no tiene las columnas requeridas.")

    if df.empty:
        raise ValueError("El archivo no contiene estudiantes.")

    for curso in CURSOS:
        df[curso] = pd.to_numeric(df[curso], errors="coerce")

    if df[CURSOS].isna().any().any():
        raise ValueError("Existen notas vacías o inválidas.")

    if not df[CURSOS].apply(lambda x: x.between(0, 20)).all().all():
        raise ValueError("Las notas deben estar entre 0 y 20.")

    df["Promedio"] = df[CURSOS].mean(axis=1).round(2)

    df["Estado"] = df["Promedio"].apply(
        lambda nota: "Aprobado" if nota >= 11 else "En riesgo"
    )

    return df


def obtener_resumen(df):
    return {
        "total": len(df),
        "aprobados": int((df["Estado"] == "Aprobado").sum()),
        "en_riesgo": int((df["Estado"] == "En riesgo").sum()),
        "promedio_general": round(float(df["Promedio"].mean()), 2)
    }


def promedio_por_curso(df):
    return df[CURSOS].mean().round(2)
