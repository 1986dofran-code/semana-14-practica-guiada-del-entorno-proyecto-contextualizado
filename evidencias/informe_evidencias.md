# Informe de evidencias - Semana 14

## Portada

- Nombre: Dorlaba Franco
- Grupo: 1
- Actividad: Practica guiada en el entorno
- Fecha: 12/06/2026

## 1. Captura del proyecto abierto en VS Code

Pega aqui la captura del proyecto abierto en Visual Studio Code.

Descripcion: el proyecto se abrio correctamente y se identificaron las carpetas principales: `data`, `src`, `reportes`, `docs`, `plantillas` y `evidencias`.

## 2. Captura de la estructura de carpetas

Pega aqui la captura de la estructura de carpetas.

Descripcion: la organizacion del proyecto permite separar datos, codigo fuente, reportes generados, documentacion y evidencias del proceso.

## 3. Verificacion del entorno

Comando usado:

```bash
python --version
```

Resultado obtenido: Python 3.13.7 esta instalado y disponible para ejecutar los scripts del proyecto.

Tambien se puede usar:

```bash
python src/00_verificar_entorno.py
```

Resultado obtenido: el script muestra la version de Python 3.13.7, la carpeta actual y confirma que el entorno puede ejecutar scripts.

## 4. Exploracion del CSV

Comando usado:

```bash
python src/01_explorar_csv.py
```

Columnas encontradas:

- `fecha`
- `finca`
- `producto`
- `cantidad`
- `unidad`
- `observacion`

Cantidad de registros: 180.

Esta exploracion permitio confirmar que la columna correcta para calcular la produccion se llama `cantidad`.

## 5. Errores corregidos

| Error | Mensaje observado | Causa | Solucion aplicada |
|---|---|---|---|
| Error 1 | `FileNotFoundError` al ejecutar `python src/main.py`. | El programa buscaba `datos/produccion.csv`, pero la carpeta correcta es `data`. | Se cambio la ruta a `BASE_DIR / "data" / "produccion.csv"`. |
| Error 2 | Error al acceder a una columna inexistente del CSV. | El codigo usaba `cantidad_producida`, pero el CSV tiene la columna `cantidad`. | Se reemplazo por `fila["cantidad"]`. |
| Error 3 | Error por variable no definida. | En el reporte se usaba `registro`, pero la variable correcta era `registros`. | Se corrigio a `len(registros)`. |
| Error 4 | Posible error al guardar el reporte si no existe la carpeta. | El programa no aseguraba la existencia de `reportes`. | Se agrego `ruta_reporte.parent.mkdir(parents=True, exist_ok=True)`. |

## 6. Resultado final

Comando usado:

```bash
python src/main.py
```

Resultado: se genero el archivo `reportes/reporte_produccion.txt`.

Contenido principal del reporte:

- Total de registros analizados: 180
- leche: 1342.7
- maiz: 7451.44
- huevos: 3911.0
- yuca: 6600.92

Verificacion final:

```bash
python src/verificar_proyecto.py
```

Resultado: proyecto verificado correctamente.

## 7. Reflexion final

En esta practica aprendi a revisar un proyecto de forma ordenada antes de corregirlo. Primero identifique la estructura de carpetas, luego explore el archivo CSV para conocer sus columnas reales y despues ejecute el programa principal para analizar los errores. Tambien comprendi la importancia de documentar cada paso en la bitacora, porque eso permite demostrar el proceso de depuracion y facilita que otra persona entienda las decisiones tomadas.
