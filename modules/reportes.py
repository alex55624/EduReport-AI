
import pandas as pd

from io import BytesIO
from datetime import datetime
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from modules.analisis import obtener_resumen


def generar_reporte_excel(estudiantes):

    archivo = BytesIO()

    resumen = obtener_resumen(estudiantes)

    datos_resumen = pd.DataFrame({
        "Indicador": [
            "Total de estudiantes",
            "Estudiantes aprobados",
            "Estudiantes en riesgo",
            "Promedio general",
            "Porcentaje de aprobacion",
            "Fecha de generacion"
        ],
        "Resultado": [
            resumen["total"],
            resumen["aprobados"],
            resumen["en_riesgo"],
            resumen["promedio_general"],
            f"{resumen['aprobados'] / resumen['total'] * 100:.2f}%",
            datetime.now().strftime("%d/%m/%Y %H:%M")
        ]
    })

    riesgo = estudiantes[
        estudiantes["Estado"] == "En riesgo"
    ]

    with pd.ExcelWriter(
        archivo,
        engine="openpyxl"
    ) as writer:

        datos_resumen.to_excel(
            writer,
            sheet_name="Resumen",
            index=False
        )

        estudiantes.to_excel(
            writer,
            sheet_name="Estudiantes",
            index=False
        )

        riesgo.to_excel(
            writer,
            sheet_name="En riesgo",
            index=False
        )

        for hoja in writer.book.worksheets:

            hoja.freeze_panes = "A2"
            hoja.auto_filter.ref = hoja.dimensions

            for celda in hoja[1]:

                celda.fill = PatternFill(
                    fill_type="solid",
                    fgColor="2563EB"
                )

                celda.font = Font(
                    color="FFFFFF",
                    bold=True
                )

                celda.alignment = Alignment(
                    horizontal="center"
                )

            for columna in hoja.columns:

                longitud = max(
                    len(str(celda.value or ""))
                    for celda in columna
                )

                letra = get_column_letter(
                    columna[0].column
                )

                hoja.column_dimensions[letra].width = min(
                    longitud + 5, 45
                )

            for fila in hoja.iter_rows(min_row=2):

                for celda in fila:

                    if celda.value == "En riesgo":

                        celda.fill = PatternFill(
                            fill_type="solid",
                            fgColor="FECACA"
                        )

                        celda.font = Font(
                            color="991B1B",
                            bold=True
                        )

                    elif celda.value == "Aprobado":

                        celda.fill = PatternFill(
                            fill_type="solid",
                            fgColor="DCFCE7"
                        )

                        celda.font = Font(
                            color="166534",
                            bold=True
                        )

    archivo.seek(0)

    return archivo.getvalue()
