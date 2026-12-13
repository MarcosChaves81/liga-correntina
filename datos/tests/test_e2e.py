import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_el_script_muestra_tabla_sin_perder_goles_por_fecha():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout
    assert "Tabla de posiciones" in salida.stdout
    assert "Equipo | Pts | PJ | PG | PE | PP | GF | GC | DIF" in salida.stdout
    assert "alvear | 6 | 2 | 2 | 0 | 0 | 4 | 0 | 4" in salida.stdout
