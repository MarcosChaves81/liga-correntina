# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
- `datos/liga.py` (función pública y presentación en consola).
- `datos/sql/posiciones.sql` (consulta requerida por el README).

## Enfoque
- Calcular estadísticas por equipo en SQL desde los partidos completos.
- Incorporar equipos con cero jugados mediante los nombres de todos los partidos.
- Ordenar de forma determinista con puntos, diferencia, goles a favor y equipo.
- Exponer la consulta desde Python e imprimirla al ejecutar el módulo.
- Preservar `goles_por_fecha` y su salida actual en consola; ampliar la salida sin alterar su contenido original.
- Mantener intactos los tests originales y comprobarlos junto con todos los tests del módulo al cierre.

## Estándares que aplican
- Python `snake_case`, type hints y docstring en función pública.
- SQL explícito, `NULL` tratado y orden determinista; consulta de hasta 25 líneas.
- Un test por criterio, con identificador CA en el nombre.

## Riesgos y casos borde
- Los partidos con un solo marcador cargado no deben aportar estadísticas.
- Equipos que solo aparecen en partidos pendientes deben quedar con valores cero.
