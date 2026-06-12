# Bitacora tecnica - Semana 14

## Datos del estudiante

- Nombre: Dorlaba Franco
- Grupo: 1
- Fecha: 12/06/2026
- Entorno utilizado: Visual Studio Code, terminal PowerShell y Python 3.13.7
- Sistema operativo: Windows

---

## Registro de acciones

| No. | Accion realizada | Comando usado | Resultado obtenido | Error o dificultad | Ajuste aplicado | Evidencia |
|---:|---|---|---|---|---|---|
| 1 | Abri el proyecto en VS Code | No aplica | Se identificaron las carpetas `data`, `src`, `reportes`, `docs`, `plantillas` y `evidencias`. | Ninguna. | Se reviso la estructura general del proyecto. | Captura 1 |
| 2 | Verifique Python | `python --version` | Python esta disponible para ejecutar los scripts del proyecto. | Ninguna. | Se continuo con la revision de archivos. | Captura 2 |
| 3 | Explore el CSV | `python src/01_explorar_csv.py` | Se encontraron 180 registros y las columnas `fecha`, `finca`, `producto`, `cantidad`, `unidad`, `observacion`. | Ninguna. | Se confirmo que la columna de produccion se llama `cantidad`. | Captura 3 |
| 4 | Ejecute el programa principal | `python src/main.py` | El programa fallo con `FileNotFoundError`. | La ruta apuntaba a `datos/produccion.csv`, pero la carpeta correcta es `data`. | Se cambio la ruta a `data/produccion.csv`. | Captura 4 |
| 5 | Corregi error 1 | Revision de `src/main.py` | El archivo CSV ya se puede localizar correctamente. | Ruta incorrecta del archivo de datos. | `DATA_FILE` quedo apuntando a `BASE_DIR / "data" / "produccion.csv"`. | Captura 5 |
| 6 | Corregi error 2 | Revision de `src/main.py` | El calculo de totales usa la columna real del CSV. | El codigo buscaba `cantidad_producida`, columna que no existe. | Se reemplazo por `fila["cantidad"]`. | Captura 6 |
| 7 | Genere el reporte final | `python src/main.py` | Se genero `reportes/reporte_produccion.txt` con 180 registros analizados y totales por producto. | Tambien habia una variable mal escrita y faltaba asegurar la carpeta `reportes`. | Se corrigio `len(registros)` y se agrego `ruta_reporte.parent.mkdir(parents=True, exist_ok=True)`. | Captura 7 |
| 8 | Verifique el proyecto | `python src/verificar_proyecto.py` | Proyecto verificado correctamente. | Ninguna. | Se confirmo que el reporte existe y contiene los elementos esperados. | Captura 8 |

---

## Reflexion tecnica

Responde con tus palabras:

1. Que problema contextual resuelve este proyecto?

Este proyecto ayuda a organizar los registros de produccion de una finca rural. Permite leer datos desde un archivo CSV, calcular los totales por producto y generar un reporte sencillo para consultar la informacion de forma mas clara.

2. Que aprendiste sobre organizacion de carpetas?

Aprendi que separar el proyecto en carpetas como `data`, `src`, `reportes`, `docs` y `evidencias` facilita encontrar los archivos, ejecutar el codigo y mantener ordenado el proceso de trabajo.

3. Que error fue mas dificil de corregir y por que?

El error mas importante fue identificar que el programa buscaba columnas o rutas que no existian. Fue necesario comparar el codigo con la estructura real del proyecto y con las columnas reales del archivo CSV.

4. Para que sirve documentar un proyecto con README, bitacora y evidencias?

Sirve para explicar el objetivo del proyecto, registrar los pasos realizados, demostrar las correcciones aplicadas y facilitar que otra persona pueda entender o revisar el trabajo.

5. Que buena practica aplicarias en futuros proyectos?

Aplicaria la buena practica de revisar primero la estructura de carpetas y los datos reales antes de programar o corregir funciones, para evitar errores de rutas, nombres de columnas o archivos faltantes.
