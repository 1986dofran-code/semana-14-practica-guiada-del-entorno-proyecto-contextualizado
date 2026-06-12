"""
Script 00 - Verificacion del entorno

Este archivo sirve para comprobar que Python funciona correctamente
antes de iniciar el desarrollo del proyecto.
"""

import sys
from pathlib import Path

print("VERIFICACION DEL ENTORNO")
print("-" * 30)
print("Version de Python:", sys.version.split()[0])
print("Carpeta actual:", Path.cwd())
print("Estado: el entorno puede ejecutar scripts de Python.")
