"""
Script 01 - Exploracion del archivo CSV

Este archivo funciona como apoyo. Te permite revisar la estructura del archivo
produccion.csv antes de corregir el programa principal.
"""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "produccion.csv"

print("EXPLORACION DEL ARCHIVO CSV")
print("-" * 35)
print("Ruta del archivo:", DATA_FILE)

with open(DATA_FILE, "r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo)
    registros = list(lector)

print("Columnas encontradas:", lector.fieldnames)
print("Cantidad de registros:", len(registros))
print("\nPrimeros 5 registros:")

for fila in registros[:5]:
    print(fila)
