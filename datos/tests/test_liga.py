import subprocess
import sys
from pathlib import Path

from liga import cargar, goles_por_fecha, posiciones


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_estadisticas_y_ordena_la_tabla(tmp_path):
    archivo = tmp_path / "partidos.csv"
    archivo.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n"
        "1,alfa,beta,2,0\n"
        "1,gamma,alfa,2,1\n"
        "2,beta,gamma,1,1\n",
        encoding="utf-8",
    )

    assert posiciones(cargar(archivo)) == [
        ("gamma", 4, 2, 1, 1, 0, 3, 2, 1),
        ("alfa", 3, 2, 1, 0, 1, 3, 2, 1),
        ("beta", 1, 2, 0, 1, 1, 1, 3, -2),
    ]


def test_ca2_incluye_equipos_sin_resultados_y_ignora_partidos_incompletos(tmp_path):
    archivo = tmp_path / "partidos.csv"
    archivo.write_text(
        "fecha,local,visitante,goles_local,goles_visitante\n"
        "1,alfa,beta,1,0\n"
        "2,gamma,delta,,\n"
        "3,gamma,alfa,2,\n",
        encoding="utf-8",
    )

    assert posiciones(cargar(archivo)) == [
        ("alfa", 3, 1, 1, 0, 0, 1, 0, 1),
        ("delta", 0, 0, 0, 0, 0, 0, 0, 0),
        ("gamma", 0, 0, 0, 0, 0, 0, 0, 0),
        ("beta", 0, 1, 0, 0, 1, 0, 1, -1),
    ]


def test_ca3_conserva_salida_de_goles_y_muestra_la_tabla():
    script = Path(__file__).parent.parent / "liga.py"
    salida = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    ).stdout

    assert "Fecha 1: 10 goles" in salida
    assert "Equipo" in salida
