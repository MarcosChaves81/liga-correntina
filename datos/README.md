# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Al ejecutar `liga.py` se muestra también la tabla de posiciones, con estadísticas y orden por puntos, diferencia de gol, goles a favor y nombre.

Probar a mano desde `datos/`: `.venv/Scripts/python.exe liga.py`. Tests: `.venv/Scripts/python.exe -m pytest`.
