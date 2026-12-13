import subprocess
import sys
from pathlib import Path

from liga import cargar, goles_por_fecha


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_estadisticas_y_puntos():
    from liga import posiciones

    filas = posiciones(cargar())

    assert {fila[0]: fila[1:] for fila in filas} == {
        "camba-cua": (2, 1, 1, 0, 4, 3, 1, 4),
        "river": (2, 0, 0, 2, 1, 3, -2, 0),
        "mandiyu": (2, 1, 1, 0, 2, 1, 1, 4),
        "boca": (2, 0, 2, 0, 3, 3, 0, 2),
        "boca-unidos": (2, 1, 1, 0, 4, 1, 3, 4),
        "alvear": (2, 1, 0, 1, 1, 3, -2, 3),
        "curupay": (2, 0, 0, 2, 0, 3, -3, 0),
        "sportivo": (2, 1, 1, 0, 3, 1, 2, 4),
    }


def test_ca2_ignora_partidos_incompletos_y_conserva_sus_equipos():
    from liga import posiciones

    base = cargar()
    base.execute(
        "INSERT INTO partidos VALUES (4, 'solo-pendiente', 'otro-pendiente', NULL, 2)"
    )

    tabla = {fila[0]: fila[1:] for fila in posiciones(base)}

    assert tabla["solo-pendiente"] == (0, 0, 0, 0, 0, 0, 0, 0)
    assert tabla["otro-pendiente"] == (0, 0, 0, 0, 0, 0, 0, 0)


def test_ca3_ordena_por_puntos_diferencia_goles_goles_a_favor_y_nombre():
    from liga import posiciones

    assert [fila[0] for fila in posiciones(cargar())] == [
        "boca-unidos",
        "sportivo",
        "camba-cua",
        "mandiyu",
        "alvear",
        "boca",
        "river",
        "curupay",
    ]


def test_ca4_muestra_posiciones_y_conserva_goles_por_fecha():
    script = Path(__file__).parent.parent / "liga.py"
    salida = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    ).stdout

    assert "Equipo" in salida and "Pts" in salida
    assert "Fecha 1: 10 goles" in salida
