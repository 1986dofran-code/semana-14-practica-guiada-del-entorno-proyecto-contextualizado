# Guia de depuracion

El archivo `src/main.py` contiene errores intencionales. Tu mision es corregirlos usando mensajes de error y evidencias.

## Metodo recomendado

1. Ejecuta el programa.
2. Lee el mensaje de error completo.
3. Busca el tipo de error: `FileNotFoundError`, `KeyError`, `NameError`, etc.
4. Identifica la linea o bloque relacionado.
5. Corrige una sola cosa.
6. Ejecuta de nuevo.
7. Registra el error y la solucion en la bitacora.

---

## Pistas sin revelar toda la solucion

### Error de ruta

Si aparece un error similar a `FileNotFoundError`, revisa si la ruta al archivo CSV usa el nombre correcto de la carpeta.

Pregunta guia: la carpeta del proyecto se llama `data` o `datos`?

### Error de columna

Si aparece `KeyError`, significa que el programa esta intentando usar una columna que no existe en el CSV.

Pregunta guia: que columnas reales muestra `python src/01_explorar_csv.py`?

### Error de variable

Si aparece `NameError`, significa que se uso una variable que no existe o esta mal escrita.

Pregunta guia: la variable se llama `registro` o `registros`?

### Error al guardar

Si el programa falla al guardar el reporte, revisa si la carpeta de destino existe. Una buena practica es crear la carpeta con:

```python
ruta_reporte.parent.mkdir(exist_ok=True)
```

---

## Tabla de registro sugerida

| Error | Tipo de error | Causa probable | Correccion aplicada |
|---|---|---|---|
| Error 1 |  |  |  |
| Error 2 |  |  |  |
| Error 3 |  |  |  |
