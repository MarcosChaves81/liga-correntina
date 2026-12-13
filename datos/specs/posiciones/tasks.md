# Tareas: Tabla de posiciones

**Módulo:** datos  
**Plan:** `plan.md`

Marcá `[x]` al terminar cada una. Orden fijo: rojo, verde, prueba humana, E2E, cierre.
Los unitarios se escriben **antes** del código (T1). Los E2E se escriben **después** del OK de la persona (T4), nunca antes.

- [x] T1 **Rojo** (testeador): calcular independientemente los resultados esperados desde los datos de entrada y la spec; escribir un test por criterio (CA-1 a CA-4), con ID en el nombre, sin alterar tests existentes; correr con `datos/.venv/Scripts/python.exe` y confirmar que fallan por falta de funcionalidad.
- [x] T2 **Verde** (codeador): implementar lo mínimo en los archivos del plan; correr unitarios con `datos/.venv/Scripts/python.exe` y confirmar que pasan. Indicar cómo probarlo a mano (menos de 5 líneas).
- [x] T3 **Prueba humana** (persona): probar a mano y dar el OK. **PARAR hasta el OK.** Solo la persona marca esta tarea.
- [x] T4 **E2E** (testeador): antes de escribirlo, calcular independientemente el resultado esperado a partir de los datos y la spec; escribir una prueba por historia (HU-1), marcada `@pytest.mark.e2e`, correrla con `datos/.venv/Scripts/python.exe` y confirmar que pasa.
- [x] T5 **Cierre y documentación** (codeador): agregar al `README.md` del módulo qué hace lo nuevo y cómo probarlo; cambiar el estado de `spec.md` a `implementada`. Resumen final: criterios e historias que pasan (menos de 8 líneas).

## Resultados de T1 y T2
- RED: los cuatro tests se ejecutaron individualmente. CA-1, CA-2 y CA-3 fallaron porque `posiciones` no existía; CA-4 falló porque la salida no tenía tabla. La importación de la funcionalidad ausente no interrumpió la recolección.
- GREEN: `datos/.venv/Scripts/python.exe -m pytest -q tests/test_liga.py` dio **5 passed**, incluidos los cuatro criterios y el test unitario original de goles por fecha.
- Cálculo independiente del CSV: ocho equipos, dos partidos jugados por equipo; orden esperado boca-unidos, sportivo, camba-cua, mandiyu, alvear, boca, river, curupay.
