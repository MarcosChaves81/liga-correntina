# Estándares: datos/

Stack: Python, SQL (SQLite), pytest. Además de [general.md](general.md).

## Nombres

| Qué | Formato | Ejemplo |
|---|---|---|
| Módulos Python | `snake_case.py` | `liga.py` |
| Funciones y variables | `snake_case` | `goles_por_fecha` |
| Constantes | `UPPER_SNAKE_CASE` | `RAIZ` |
| Consultas SQL | `sql/<nombre_consulta>.sql` | `goles_por_fecha.sql` |
| CSV | `data/<plural>.csv` | `partidos.csv` |
| Tablas y columnas SQL | `snake_case`, plural la tabla | `partidos`, `goles_local` |
| Tests | `tests/test_<tema>.py` | `test_liga.py` |
| Funciones de test | `test_ca<N>_<frase>` | `test_ca1_suma_goles_por_fecha` |
| E2E | `tests/test_e2e.py`, `@pytest.mark.e2e` | |

## Arquitectura

```
liga.py       cargar (CSV -> SQLite) y consultar (ejecuta sql/<nombre>.sql)
sql/          una consulta por archivo
data/         CSV de ejemplo
tests/        pytest
```

- El SQL vive en `sql/`, nunca como string largo dentro de Python.
- Una función Python por consulta, que solo llama a `consultar`.
- Base SQLite en memoria; el CSV es la fuente.
- Sin pandas ni dependencias nuevas.

## SQL

- Palabras clave en MAYÚSCULA, una cláusula por línea.
- Siempre columnas explícitas; prohibido `SELECT *`.
- Siempre alias con `AS`. Parámetros con `?`, nunca concatenar strings.
- Partidos sin jugar tienen goles `NULL`: se tratan explícitamente.
- Consulta: máximo 25 líneas.

## Python

- Type hints en funciones nuevas.
- Docstring de una línea en funciones públicas.
- `pathlib.Path`, no concatenar rutas con strings.

## Tests

- pytest. Comandos: `python -m pytest -m "not e2e"` y `python -m pytest -m e2e`.

## Principios de desarrollo

- Priorizar la simplicidad, legibilidad y mantenibilidad del código.
- Implementar únicamente lo definido en la especificación aprobada.
- Evitar funciones, dependencias y abstracciones innecesarias.

## Calidad de datos

- No modificar los archivos CSV originales para corregir resultados.
- Diferenciar los valores nulos de los valores iguales a cero.
- Definir explícitamente el nivel de granularidad de cada resultado.
- Evitar la duplicación de registros durante las transformaciones.
- Establecer un orden determinista cuando los resultados requieran ordenamiento.

## Buenas prácticas SQL

- Utilizar CTE cuando faciliten la comprensión de una consulta.
- Emplear nombres descriptivos para las CTE y los alias.
- Separar las etapas de transformación cuando mejore la legibilidad.
- Centralizar la lógica de cálculo en SQL, evitando duplicarla en Python.

## Validación y trazabilidad

- Cada prueba debe estar vinculada a un criterio de aceptación.
- Contemplar casos límite definidos en la especificación.
- Verificar la coherencia de los resultados mediante cálculos manuales durante la prueba humana.
- No incorporar funcionalidades fuera del alcance aprobado.