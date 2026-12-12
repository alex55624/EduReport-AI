
import streamlit as st
import pandas as pd
import plotly.express as px
from modules.inteligencia import generar_recomendaciones
from modules.reportes import generar_reporte_excel
from modules.analisis import (
    analizar_estudiantes,
    obtener_resumen,
    promedio_por_curso
)

st.set_page_config(
    page_title="EduReport AI",
    page_icon="🎓",
    layout="wide"
)

# Diseño de la interfaz
st.markdown("""
<style>
.stApp {
    background-color: #f1f5f9;
    color: #1e293b;
}
[data-testid="stSidebar"] {
    background-color: #dbeafe;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dbeafe;
}
</style>
""", unsafe_allow_html=True)

# Menú lateral
with st.sidebar:
    st.title("🎓 EduReport AI")
    st.caption("Sistema de análisis académico")

    opcion = st.radio(
        "Menú principal",
        [
            "Inicio",
            "Estudiantes",
            "Análisis IA",
            "Reportes"
        ]
    )

    st.divider()

    archivo = st.file_uploader(
        "Cargar notas",
        type=["csv", "xlsx"]
    )

    st.info("Si no cargas un archivo, se utilizarán datos de ejemplo.")

# Carga y procesamiento de datos
try:
    if archivo is not None:
        if archivo.name.endswith(".csv"):
            datos = pd.read_csv(archivo)
        else:
            datos = pd.read_excel(archivo)
    else:
        datos = pd.read_csv("data/estudiantes.csv")

    estudiantes = analizar_estudiantes(datos)
    resumen = obtener_resumen(estudiantes)

except Exception as error:
    st.error(f"Error al procesar los datos: {error}")
    st.stop()

# Página de inicio
if opcion == "Inicio":

    st.title("Panel de rendimiento académico")

    st.write(
        "Visualiza las calificaciones e identifica "
        "estudiantes que necesitan apoyo académico."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Estudiantes", resumen["total"])
    c2.metric("Aprobados", resumen["aprobados"])
    c3.metric("En riesgo", resumen["en_riesgo"])
    c4.metric("Promedio general", resumen["promedio_general"])

    st.divider()

    izquierda, derecha = st.columns(2)

    with izquierda:
        st.subheader("Promedio por curso")

        promedios = promedio_por_curso(estudiantes)

        grafico = px.bar(
            x=promedios.index,
            y=promedios.values,
            labels={"x": "Curso", "y": "Promedio"},
            color=promedios.index,
            text_auto=True
        )

        grafico.update_yaxes(range=[0, 20])
        grafico.update_layout(showlegend=False)

        st.plotly_chart(grafico, use_container_width=True)

    with derecha:
        st.subheader("Estado académico")

        estados = estudiantes["Estado"].value_counts()

        grafico_estado = px.pie(
            names=estados.index,
            values=estados.values,
            hole=0.5,
            color=estados.index,
            color_discrete_map={
                "Aprobado": "#16a34a",
                "En riesgo": "#ef4444"
            }
        )

        st.plotly_chart(
            grafico_estado,
            use_container_width=True
        )

    st.subheader("⚠️ Alertas académicas")

    riesgo = estudiantes[
        estudiantes["Estado"] == "En riesgo"
    ]

    if riesgo.empty:
        st.success("No se encontraron estudiantes en riesgo.")
    else:
        st.warning(
            f"Se identificaron {len(riesgo)} estudiantes "
            "que necesitan apoyo académico."
        )

        st.dataframe(
            riesgo,
            use_container_width=True,
            hide_index=True
        )

# Página de estudiantes
elif opcion == "Estudiantes":

    st.title("Registro de estudiantes")

    filtro = st.selectbox(
        "Filtrar por estado",
        ["Todos", "Aprobado", "En riesgo"]
    )

    busqueda = st.text_input("Buscar estudiante")

    tabla = estudiantes.copy()

    if filtro != "Todos":
        tabla = tabla[tabla["Estado"] == filtro]

    if busqueda:
        tabla = tabla[
            tabla["Estudiante"].astype(str).str.contains(
                busqueda,
                case=False,
                regex=False
            )
        ]

    st.dataframe(
        tabla,
        use_container_width=True,
        hide_index=True
    )

# Página de inteligencia artificial

elif opcion == "Análisis IA":

    st.title("🤖 Análisis inteligente")

    st.write(
        "Genera recomendaciones académicas personalizadas "
        "mediante inteligencia artificial."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Estudiantes", resumen["total"])
    c2.metric("En riesgo", resumen["en_riesgo"])
    c3.metric("Promedio general", resumen["promedio_general"])

    st.divider()

    st.info(
        "La inteligencia artificial analizará los resultados "
        "y propondrá estrategias de mejora académica."
    )

    firma = estudiantes.to_csv(index=False)

    if st.session_state.get("datos_ia") != firma:
        st.session_state["datos_ia"] = firma
        st.session_state.pop("informe_ia", None)

    if st.button(
        "✨ Generar análisis con IA",
        type="primary"
    ):

        with st.spinner("Analizando rendimiento académico..."):

            try:
                resultado = generar_recomendaciones(estudiantes)

                st.session_state["informe_ia"] = resultado

                st.success("Análisis generado correctamente.")

            except Exception as error:
                st.error(
                    f"No se pudo generar el análisis: "
                    f"{type(error).__name__}"
                )

    if st.session_state.get("informe_ia"):

        st.divider()

        st.subheader("Resultados del análisis inteligente")

        st.markdown(st.session_state["informe_ia"])

        st.download_button(
            label="Descargar recomendaciones",
            data=st.session_state["informe_ia"],
            file_name="recomendaciones_ia.txt",
            mime="text/plain"
        )


# Página de reportes

elif opcion == "Reportes":

    st.title("📄 Reportes académicos")

    st.write(
        "Genera y descarga reportes académicos "
        "de manera automatizada."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Estudiantes", resumen["total"])
    c2.metric("Aprobados", resumen["aprobados"])
    c3.metric("En riesgo", resumen["en_riesgo"])

    st.divider()

    st.subheader("Vista previa del reporte")

    st.dataframe(
        estudiantes,
        width="stretch",
        hide_index=True
    )

    st.divider()

    st.subheader("Descargar reportes")

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            label="📊 Descargar reporte Excel",
            data=generar_reporte_excel(estudiantes),
            file_name="EduReport_Reporte_Academico.xlsx",
            mime=(
                "application/vnd.openxmlformats-"
                "officedocument.spreadsheetml.sheet"
            ),
            type="primary"
        )

    with col2:

        csv = estudiantes.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="📄 Descargar reporte CSV",
            data=csv,
            file_name="reporte_academico.csv",
            mime="text/csv"
        )

    st.success(
        "Los reportes se generan automáticamente "
        "a partir de las calificaciones procesadas."
    )


    csv = estudiantes.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Descargar reporte CSV",
        data=csv,
        file_name="reporte_academico.csv",
        mime="text/csv"
    )

st.divider()
st.caption("EduReport AI | Proyecto universitario UTP")
