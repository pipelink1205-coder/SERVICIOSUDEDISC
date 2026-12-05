"""Lectura del consolidado BD (hoja ESTADISTICA PERSONAS)."""
import os
from pathlib import Path

import pytest

from app.ingesta.lector import leer_libro

CONSOLIDADO = os.getenv("EPI_LIBRO_CONSOLIDADO", "")
ruta = Path(CONSOLIDADO)

pytestmark = pytest.mark.skipif(
    not ruta.is_file(), reason="Define EPI_LIBRO_CONSOLIDADO con la ruta del consolidado 2026"
)


@pytest.fixture(scope="module")
def res():
    return leer_libro(ruta)


def test_hoja_y_periodo(res):
    assert res.hoja == "ESTADISTICA PERSONAS"
    assert (res.anio, res.mes_corte) == (2026, 10)


def test_indicador_desde_valor_estadistico(res):
    assert res.atenciones["indicador_cod"].notna().all()
    assert res.atenciones["indicador"].notna().all()


def test_conteos_conocidos(res):
    assert len(res.atenciones) == 9848
    assert res.atenciones["persona"].nunique() == 8534
    assert sorted(res.atenciones["mes"].unique().astype(int).tolist()) == [3, 4, 5, 6, 8, 9, 10]