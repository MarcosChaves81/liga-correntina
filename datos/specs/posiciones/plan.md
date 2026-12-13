# Plan: Tabla de posiciones

**Módulo:** datos  
**Spec:** `spec.md`

## Archivo de código
Rutas necesarias según el README y la arquitectura del módulo:

- `liga.py` (función de consulta y presentación al ejecutar).
- `sql/posiciones.sql` (cálculo de la clasificación).

## Enfoque
- Agregar una consulta SQL que derive estadísticas por equipo solo de partidos completos y calcule puntos y diferencia de goles.
- Tomar los equipos de todos los partidos para conservar también aquellos que solo figuran en partidos pendientes.
- Exponer el resultado desde `liga.py` y presentar sus columnas en la ejecución directa.
- Agregar pruebas unitarias por criterio sin modificar el test existente y una prueba E2E por historia tras la aprobación humana.

## Estándares que aplican
- Nombres Python y SQL en `snake_case`; consulta separada en `sql/`; SQL con columnas explícitas, alias y palabras clave en mayúscula.
- Type hints y docstring de una línea en funciones públicas nuevas; rutas con `pathlib.Path`.
- Límites: 20 líneas por función, 150 por archivo de código y 25 por consulta SQL.
- Orden determinista y tratamiento explícito de goles `NULL`; sin dependencias nuevas ni cambios al CSV.

## Riesgos y casos borde
- Los goles nulos deben excluirse del cálculo del partido sin perder los equipos de la clasificación.
- Los equipos sin partidos completos deben tener estadísticas cero.
- Los empates en todos los indicadores numéricos deben resolverse por nombre ascendente.
