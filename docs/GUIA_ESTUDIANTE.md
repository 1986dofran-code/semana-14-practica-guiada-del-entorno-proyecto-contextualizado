# Guia del estudiante - Semana 14
## Practica guiada en el entorno: proyecto sencillo contextualizado

## 1. Sentido de la actividad

En esta practica vas a trabajar con un proyecto base. No vas a crear todos los archivos desde cero, pero si debes entender la estructura, ejecutar scripts, corregir errores y documentar el proceso.

La actividad tiene como finalidad que comprendas como se organiza un proyecto sencillo contextualizado: primero se entiende el problema, luego se revisan los datos, despues se ejecuta el programa, se corrigen errores, se generan resultados y finalmente se documenta todo.

---

## 2. Que significa proyecto contextualizado

Un proyecto contextualizado responde a una situacion real o cercana. En este caso, el contexto es una finca rural que registra productos como leche, maiz, yuca y huevos. El programa debe ayudar a organizar esa informacion y generar un reporte.

No se busca un sistema grande. Se busca una solucion pequena, clara, organizada y verificable.

---

## 3. Antes de programar: planificacion

Antes de tocar el codigo, abre la plantilla `plantillas/planificacion.md` y leela. Esa plantilla te ayuda a responder preguntas clave:

- Que problema voy a resolver?
- Que datos tengo?
- Que resultado debe producir el programa?
- Como voy a comprobar que funciona?
- Que evidencias voy a entregar?

Esta parte es importante porque un proyecto sin planificacion suele terminar con archivos desordenados, codigo dificil de entender y errores dificiles de corregir.

---

## 4. Reconocimiento de carpetas

Observa la estructura:

- `data/`: guarda los datos de entrada, como archivos CSV.
- `src/`: guarda los scripts de Python.
- `reportes/`: guarda resultados generados por el programa.
- `evidencias/`: guarda la bitacora y registros del proceso.
- `docs/`: contiene guias, rubrica y documentos de apoyo.
- `plantillas/`: contiene formatos que puedes copiar o completar.

Esta organizacion es una buena practica porque separa datos, codigo, documentos y resultados.

---

## 5. Paso a paso de la practica

### Paso 1: Abre el proyecto en VS Code

1. Descomprime el ZIP.
2. Abre Visual Studio Code.
3. Usa la opcion `File > Open Folder` o `Archivo > Abrir carpeta`.
4. Selecciona la carpeta completa del proyecto.

Evidencia: captura del proyecto abierto en VS Code.

### Paso 2: Verifica Python

Abre la terminal integrada y ejecuta:

```bash
python --version
```

Si no funciona, prueba:

```bash
python3 --version
```

Evidencia: captura de la version de Python.

### Paso 3: Ejecuta el script de verificacion

```bash
python src/00_verificar_entorno.py
```

Este script comprueba que el entorno puede ejecutar archivos Python.

### Paso 4: Explora el CSV

```bash
python src/01_explorar_csv.py
```

Este comando muestra las columnas reales del archivo `data/produccion.csv`. Debes observar bien los nombres de columnas porque te ayudaran a corregir errores del programa principal.

### Paso 5: Ejecuta el programa principal

```bash
python src/main.py
```

El archivo tiene errores intencionales. No te preocupes si falla. La idea es que leas el mensaje de error, identifiques la causa y apliques una correccion.

### Paso 6: Corrige los errores

Usa el documento `docs/guia_depuracion.md`. No corrijas al azar. Sigue este metodo:

1. Lee el mensaje de error.
2. Identifica el archivo y la linea aproximada.
3. Relaciona el error con el bloque del codigo.
4. Corrige una sola cosa.
5. Ejecuta nuevamente.
6. Registra lo ocurrido en la bitacora.

### Paso 7: Verifica el resultado final

Cuando el programa funcione, debe generar:

```text
reportes/reporte_produccion.txt
```

Despues ejecuta:

```bash
python src/verificar_proyecto.py
```

Si el verificador aprueba, puedes completar tu informe de evidencias.

---

## 6. Que debes entregar

Debes entregar un PDF o documento con:

1. Captura del proyecto abierto en VS Code.
2. Captura de la estructura de carpetas.
3. Captura de la version de Python.
4. Captura de la exploracion del CSV.
5. Capturas de errores encontrados y correcciones.
6. Captura del reporte generado.
7. Bitacora tecnica completa.
8. Reflexion final.

---

## 7. Recomendacion final

No te limites a copiar comandos. Lee cada salida de la terminal. En programacion, los mensajes de error no son enemigos: son pistas para encontrar el problema.
