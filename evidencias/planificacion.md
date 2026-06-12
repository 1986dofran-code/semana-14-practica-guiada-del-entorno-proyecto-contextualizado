# Planificacion del proyecto sencillo contextualizado

## 1. Nombre del proyecto

Reporte de produccion rural.

## 2. Problema contextual

Una finca rural necesita organizar sus registros de produccion porque actualmente tiene datos mezclados de leche, maiz, yuca y huevos. La solucion debe leer esos registros, procesarlos y mostrar los totales por producto.

## 3. Usuario o beneficiario

Los beneficiarios son la finca rural, la comunidad educativa y las personas encargadas de revisar o analizar los registros de produccion.

## 4. Objetivo del proyecto

Crear una solucion sencilla en Python que lea el archivo `data/produccion.csv`, calcule los totales de produccion por producto y genere un reporte en la carpeta `reportes`.

## 5. Datos de entrada

| Dato | Descripcion | Ejemplo |
|---|---|---|
| fecha | Dia del registro | 2026-05-01 |
| finca | Nombre de la finca | La Esperanza |
| producto | Producto registrado | leche |
| cantidad | Valor producido | 33.21 |
| unidad | Unidad de medida | litros |
| observacion | Comentario del registro | lluvia leve |

## 6. Proceso esperado

1. Leer el archivo CSV ubicado en `data/produccion.csv`.
2. Revisar los registros y sus columnas.
3. Agrupar los datos por producto.
4. Sumar las cantidades de cada producto.
5. Construir un reporte con el total de registros y los totales calculados.
6. Guardar el reporte en `reportes/reporte_produccion.txt`.

## 7. Salida esperada

El programa debe generar un archivo llamado `reporte_produccion.txt` con el titulo del reporte, el total de registros analizados, los totales por producto y una conclusion tecnica.

## 8. Criterios de aceptacion

- [x] El proyecto abre en VS Code.
- [x] El CSV se puede leer correctamente.
- [x] El script se ejecuta sin errores.
- [x] Se genera un reporte en la carpeta reportes.
- [x] El README explica como ejecutar el proyecto.
- [x] La bitacora registra errores y correcciones.
