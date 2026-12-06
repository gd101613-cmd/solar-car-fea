import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from solarcar_fea.inp_writer import write_inp
from solarcar_fea.materials import get_material
from solarcar_fea.mesh import beam_mesh
from solarcar_fea.report import cantilever_tip_deflection


def test_mesh_counts():
    m = beam_mesh(1, 0.1, 0.1, nx=4, ny=2, nz=3)
    assert len(m.nodes) == 5 * 3 * 4
    assert len(m.elements) == 4 * 2 * 3
    assert len(m.fixed) == len(m.tip) == 3 * 4


def test_inp_written(tmp_path):
    m = beam_mesh(1, 0.1, 0.1, nx=4, ny=2, nz=2)
    p = tmp_path / "a.inp"
    write_inp(p, m, get_material("aluminum_6061_T6"), -100.0)
    text = p.read_text()
    for key in ("*NODE", "*ELEMENT", "*ELASTIC", "*CLOAD", "*END STEP"):
        assert key in text


def test_reference_deflection():
    # P=1000 N, L=1 m, E=200 GPa, 0.1 x 0.1 m section -> 1000/(3*200e9*8.333e-6)
    d = cantilever_tip_deflection(1000, 1.0, 200e9, 0.1, 0.1)
    assert abs(d - 2.0e-4) < 1e-6
