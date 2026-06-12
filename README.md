# Semana 14 - Proyecto sencillo contextualizado
## Practica guiada en el entorno: planificacion, buenas practicas y documentacion

Este ZIP es una base de trabajo para abrir en Visual Studio Code y desarrollar una practica guiada sobre la construccion de un proyecto sencillo contextualizado.

El objetivo no es recibir un proyecto terminado. El objetivo es aprender a trabajar como en un proyecto real: planear, organizar carpetas, revisar datos, ejecutar scripts, corregir errores, documentar el proceso y entregar evidencias.

---

## Caso de trabajo

Una finca rural necesita organizar sus registros de produccion. Actualmente tiene datos mezclados de leche, maiz, yuca y huevos. La comunidad educativa quiere crear una mini-solucion que lea esos datos desde un archivo CSV, calcule totales por producto y genere un reporte sencillo.

Tu trabajo consiste en completar y corregir el proyecto base.

---

## Estructura del proyecto

```text
Proyecto_Contextualizado_Semana14_Base/
|
|-- README.md
|-- requirements.txt
|
|-- data/
|   |-- produccion.csv
|
|-- src/
|   |-- 00_verificar_entorno.py
|   |-- 01_explorar_csv.py
|   |-- main.py
|   |-- verificar_proyecto.py
|
|-- reportes/
|   |-- .gitkeep
|
|-- evidencias/
|   |-- bitacora.md
|
|-- plantillas/
|   |-- planificacion.md
|   |-- informe_evidencias.md
|   |-- README_PROYECTO_PLANTILLA.md
|
|-- docs/
    |-- GUIA_ESTUDIANTE.md
    |-- explicacion_bloque_a_bloque.md
    |-- guia_depuracion.md
    |-- checklist_entrega.md
    |-- rubrica.md
    |-- descripcion_moodle.txt
```

---

## Comandos principales

Desde la terminal integrada de VS Code, ejecuta:

```bash
python --version
python src/00_verificar_entorno.py
python src/01_explorar_csv.py
python src/main.py
python src/verificar_proyecto.py
```

En algunos equipos puede ser necesario usar `python3` en lugar de `python`.

---

## Importante

El archivo `src/main.py` tiene errores intencionales. Debes corregirlos usando la guia de depuracion y registrar cada error en la bitacora.

No borres las carpetas del proyecto. Debes mantener la organizacion y entregar evidencias de tu proceso.
