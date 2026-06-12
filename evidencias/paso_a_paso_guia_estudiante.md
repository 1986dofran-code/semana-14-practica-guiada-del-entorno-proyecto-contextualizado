# Paso a paso segun la guia del estudiante

## Paso 1: Abrir el proyecto en VS Code

Estado: completado.

Se abrio la carpeta del proyecto en Visual Studio Code. La carpeta correcta de trabajo es:

```text
Proyecto_Contextualizado_Semana14_Base-main\Proyecto_Contextualizado_Semana14_Base-main
```

## Paso 2: Verificar Python

Estado: completado.

Comando usado:

```bash
python --version
```

Resultado:

```text
Python 3.13.7
```

## Paso 3: Ejecutar el script de verificacion

Estado: completado.

Comando usado:

```bash
python src/00_verificar_entorno.py
```

Resultado:

```text
VERIFICACION DEL ENTORNO
Version de Python: 3.13.7
Estado: el entorno puede ejecutar scripts de Python.
```

## Paso 4: Explorar el CSV

Estado: completado.

Comando usado:

```bash
python src/01_explorar_csv.py
```

Resultado:

- Archivo revisado: `data/produccion.csv`
- Columnas encontradas: `fecha`, `finca`, `producto`, `cantidad`, `unidad`, `observacion`
- Cantidad de registros: 180

## Paso 5: Ejecutar el programa principal

Estado: completado.

Comando usado:

```bash
python src/main.py
```

Resultado: el programa se ejecuto correctamente y genero el reporte final.

## Paso 6: Corregir los errores

Estado: completado.

Errores corregidos:

| Error | Causa | Correccion |
|---|---|---|
| Ruta incorrecta | El codigo buscaba la carpeta `datos`. | Se cambio a `data`. |
| Columna incorrecta | El codigo usaba `cantidad_producida`. | Se cambio a `cantidad`. |
| Variable incorrecta | El codigo usaba `registro`. | Se cambio a `registros`. |
| Carpeta de salida | No se aseguraba que existiera `reportes`. | Se agrego la creacion de carpeta antes de guardar. |

## Paso 7: Verificar el resultado final

Estado: completado.

Comando usado:

```bash
python src/verificar_proyecto.py
```

Resultado:

```text
Proyecto verificado correctamente.
```

Archivo generado:

```text
reportes/reporte_produccion.txt
```

## Resultado del reporte

El reporte final contiene:

- Total de registros analizados: 180
- leche: 1342.7
- maiz: 7451.44
- huevos: 3911.0
- yuca: 6600.92

## Evidencias pendientes para el documento final

Estas evidencias deben pegarse manualmente como capturas:

- Proyecto abierto en VS Code.
- Estructura de carpetas.
- Version de Python.
- Exploracion del CSV.
- Ejecucion del programa principal.
- Reporte generado.
- Verificacion del proyecto.
