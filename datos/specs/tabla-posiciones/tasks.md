# Tareas: Tabla de posiciones

**Módulo:** datos
**Plan:** `plan.md`

Marcá `[x]` al terminar cada una. Orden fijo: rojo, verde, prueba humana, E2E, cierre.

- [x] T1 **Rojo**: tests unitarios CA-1, CA-2 y CA-3; fase RED confirmada durante recolección: `ImportError: cannot import name 'posiciones' from 'liga'` al correr `datos/.venv/Scripts/python.exe -m pytest -m "not e2e"`.
- [x] T2 **Verde**: consulta SQL, función y presentación mínima implementadas. Incidencia para `revision.md`: el resultado esperado original de CA-2 ubicaba `beta` (diferencia -1) antes de `delta` y `gamma` (diferencia 0), contradiciendo el orden aprobado por diferencia descendente y equipo ascendente. La persona autorizó exclusivamente corregir el orden esperado a alfa, delta, gamma, beta; spec sin cambios. Sin eliminar pruebas ni flexibilizar validaciones.
- [x] T3 **Prueba humana**: la persona prueba y da OK; solo la persona marca esta tarea.
- [ ] T4 **E2E**: incompleta. `tests/test_e2e.py::test_hu1_el_script_muestra_tabla_sin_perder_goles_por_fecha` falla porque espera para Alvear 6 puntos, 2 victorias y 4 goles a favor; el CSV indica derrota 0-3 ante Boca Unidos y victoria 1-0 ante Curupay, por lo que la spec implica 3 puntos, 1 ganado, 1 perdido, GF 1, GC 3 y diferencia -2. Incidencia para `revision.md`: expectativa E2E contradice CSV y spec. Mantener el fallo hasta instrucción del profesor; no modificar test ni código.
- [ ] T5 **Cierre y documentación**: pendiente de resolución del E2E. Incidencia para `revision.md`: el test CA-2 originalmente ordenaba `beta` antes de `delta` y `gamma`, contradiciendo el desempate aprobado (diferencia de gol descendente). La persona autorizó exclusivamente corregir su orden esperado a alfa, delta, gamma, beta; spec sin cambios. El cambio fue realizado con autorización humana. El E2E actual permanece fallido por expectativa de Alvear incompatible con CSV/spec. No cerrar ni cambiar estado de spec hasta indicación del profesor.
