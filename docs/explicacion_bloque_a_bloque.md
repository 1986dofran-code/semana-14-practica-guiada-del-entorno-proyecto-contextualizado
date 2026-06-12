# Explicacion bloque a bloque del archivo src/main.py

## Bloque 1: Rutas del proyecto

Este bloque define donde esta la carpeta principal del proyecto y donde estan los archivos importantes. Usar rutas con `Path` permite que el programa funcione mejor aunque se ejecute desde diferentes ubicaciones.

Conceptos clave:

- `Path`: herramienta de Python para manejar rutas.
- `BASE_DIR`: carpeta principal del proyecto.
- `DATA_FILE`: ruta al archivo CSV.
- `REPORT_FILE`: ruta al archivo que se generara.

## Bloque 2: Carga de datos

La funcion `cargar_datos` abre el archivo CSV y convierte cada fila en un diccionario. Esto facilita acceder a columnas por nombre.

Ejemplo: si una fila tiene la columna `producto`, se puede usar `fila["producto"]`.

## Bloque 3: Calculo de totales

La funcion `calcular_totales_por_producto` recorre todos los registros y suma la cantidad producida por cada producto.

Ejemplo: todas las filas donde `producto` sea `leche` se acumulan en el total de leche.

## Bloque 4: Construccion del reporte

La funcion `construir_reporte` crea el texto que luego se guardara. Un reporte debe ser claro, tener titulo, resultados y una conclusion.

## Bloque 5: Guardado del reporte

La funcion `guardar_reporte` escribe el reporte en un archivo `.txt`. Antes de guardar, es buena practica comprobar que la carpeta de destino exista.

## Bloque 6: Flujo principal

La funcion `main` organiza el proceso completo:

1. Cargar datos.
2. Calcular totales.
3. Construir el reporte.
4. Guardar el reporte.
5. Mostrar resultados en pantalla.

Este orden permite entender el programa como una secuencia logica.
