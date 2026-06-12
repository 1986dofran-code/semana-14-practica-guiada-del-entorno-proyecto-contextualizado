"""
Verificador del proyecto

Ejecuta este archivo despues de corregir src/main.py.
El verificador no corrige tu codigo: solo revisa si el resultado final existe
y contiene informacion minima esperada.
"""

from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent.parent
MAIN_FILE = BASE_DIR / "src" / "main.py"
REPORT_FILE = BASE_DIR / "reportes" / "reporte_produccion.txt"

print("VERIFICADOR DEL PROYECTO")
print("-" * 30)

resultado = subprocess.run(
    [sys.executable, str(MAIN_FILE)],
    cwd=BASE_DIR,
    text=True,
    capture_output=True,
)

if resultado.returncode != 0:
    print("El proyecto todavia tiene errores de ejecucion.")
    print("\nSalida de error:")
    print(resultado.stderr)
    raise SystemExit(1)

if not REPORT_FILE.exists():
    print("El script se ejecuto, pero no se encontro el archivo de reporte esperado:")
    print(REPORT_FILE)
    raise SystemExit(1)

contenido = REPORT_FILE.read_text(encoding="utf-8")
criterios = [
    "REPORTE DE PRODUCCION RURAL",
    "Total de registros analizados",
    "Totales por producto",
    "Conclusion tecnica",
]

faltantes = [texto for texto in criterios if texto not in contenido]

if faltantes:
    print("El reporte existe, pero le faltan elementos importantes:")
    for item in faltantes:
        print("-", item)
    raise SystemExit(1)

print("Proyecto verificado correctamente.")
print("Reporte generado:", REPORT_FILE)
print("Ahora completa tu bitacora y tu informe de evidencias.")
