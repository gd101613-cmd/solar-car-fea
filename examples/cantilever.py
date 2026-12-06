"""End-to-end example: mesh -> .inp -> CalculiX -> report.

Usage:
    python examples/cantilever.py            # needs CalculiX (ccx) on PATH
    python examples/cantilever.py --dry-run  # only writes the .inp and prints the reference answer
"""
import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from solarcar_fea.inp_writer import write_inp            # noqa: E402
from solarcar_fea.materials import get_material          # noqa: E402
from solarcar_fea.mesh import beam_mesh                  # noqa: E402
from solarcar_fea.report import (cantilever_tip_deflection,  # noqa: E402
                                 make_report, max_bending_stress)
from solarcar_fea.run import read_tip_displacements, run_ccx  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--case", default=str(ROOT / "loadcases" / "cantilever_validation.yaml"))
    ap.add_argument("--out", default=str(ROOT / "examples" / "output"))
    args = ap.parse_args()

    case = yaml.safe_load(open(args.case, encoding="utf-8"))
    mat = get_material(case["material"])
    g, m, P = case["geometry"], case["mesh"], case["load"]["tip_force_z"]

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    inp = out / "cantilever.inp"

    mesh = beam_mesh(g["length"], g["width"], g["height"], m["nx"], m["ny"], m["nz"])
    write_inp(inp, mesh, mat, P, title=case["title"])

    ref = cantilever_tip_deflection(P, g["length"], mat["E"], g["width"], g["height"])
    sigma = max_bending_stress(P, g["length"], g["width"], g["height"])
    print(f"Wrote {inp}  ({len(mesh.nodes)} nodes, {len(mesh.elements)} elements)")
    print(f"Analytic tip deflection: {ref * 1e3:.4f} mm")

    if args.dry_run:
        return
    dat = run_ccx(inp)
    uz = read_tip_displacements(dat)[:, 2].mean()
    report = make_report(case, abs(uz), ref, sigma, mat["yield_strength"])
    (out / "report.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
