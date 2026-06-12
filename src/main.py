"""
Proyecto principal - Reporte de produccion rural

Este archivo tiene errores intencionales para que practiques depuracion,
verificacion de resultados y documentacion tecnica.

Tu objetivo:
1. Ejecutar este archivo desde la terminal.
2. Leer los mensajes de error.
3. Corregir cada problema.
4. Registrar cada correccion en evidencias/bitacora.md.
5. Generar el archivo reportes/reporte_produccion.txt.

No cambies el objetivo del programa. Corrige el proyecto manteniendo la idea:
leer data/produccion.csv, calcular totales por producto y generar un reporte.
"""

import csv
from pathlib import Path

# -----------------------------------------------------------------------------
# BLOQUE 1: RUTAS DEL PROYECTO
# -----------------------------------------------------------------------------
# BASE_DIR representa la carpeta principal del proyecto.
# A partir de esta ruta se construyen las rutas hacia data/ y reportes/.

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "produccion.csv"

REPORT_FILE = BASE_DIR / "reportes" / "reporte_produccion.txt"


# -----------------------------------------------------------------------------
# BLOQUE 2: CARGA DE DATOS
# -----------------------------------------------------------------------------
def cargar_datos(ruta_csv):
    """Lee un archivo CSV y devuelve una lista de registros."""
    with open(ruta_csv, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        return list(lector)


# -----------------------------------------------------------------------------
# BLOQUE 3: CALCULO DE TOTALES
# -----------------------------------------------------------------------------
def calcular_totales_por_producto(registros):
    """Calcula el total de cantidad por cada producto."""
    totales = {}

    for fila in registros:
        producto = fila["producto"]

        cantidad = float(fila["cantidad"])

        if producto not in totales:
            totales[producto] = 0

        totales[producto] += cantidad

    return totales


# -----------------------------------------------------------------------------
# BLOQUE 4: CONSTRUCCION DEL REPORTE
# -----------------------------------------------------------------------------
def construir_reporte(registros, totales):
    """Construye el texto que se guardara en el reporte final."""
    lineas = []
    lineas.append("REPORTE DE PRODUCCION RURAL")
    lineas.append("=" * 35)
    lineas.append("")

    lineas.append(f"Total de registros analizados: {len(registros)}")
    lineas.append("")

    lineas.append("Totales por producto:")
    for producto, total in totales.items():
        lineas.append(f"- {producto}: {round(total, 2)}")

    lineas.append("")
    lineas.append("Conclusion tecnica:")
    lineas.append("El programa permite leer datos rurales, procesarlos y generar un reporte basico.")

    return "\n".join(lineas)


# -----------------------------------------------------------------------------
# BLOQUE 5: GUARDADO DEL REPORTE
# -----------------------------------------------------------------------------
def guardar_reporte(ruta_reporte, contenido):
    """Guarda el reporte en un archivo de texto."""

    ruta_reporte.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta_reporte, "w", encoding="utf-8") as archivo:
        archivo.write(contenido)


# -----------------------------------------------------------------------------
# BLOQUE 6: FLUJO PRINCIPAL
# -----------------------------------------------------------------------------
def main():
    """Ejecuta el flujo principal del proyecto."""
    registros = cargar_datos(DATA_FILE)
    totales = calcular_totales_por_producto(registros)
    reporte = construir_reporte(registros, totales)
    guardar_reporte(REPORT_FILE, reporte)

    print(reporte)
    print("\nReporte generado en:", REPORT_FILE)


if __name__ == "__main__":
    main()
