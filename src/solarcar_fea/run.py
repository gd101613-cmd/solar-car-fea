"""Run CalculiX and parse tip displacements from the .dat output."""
import shutil
import subprocess
from pathlib import Path
import numpy as np


def run_ccx(inp_path, ccx="ccx"):
    """Run CalculiX on <job>.inp (pass the path; the '.inp' suffix is stripped)."""
    exe = shutil.which(ccx)
    if exe is None:
        raise RuntimeError(
            "CalculiX ('ccx') not found on PATH. Install it "
            "(e.g. 'sudo apt install calculix-ccx') or use --dry-run."
        )
    job = str(Path(inp_path).with_suffix(""))
    subprocess.run([exe, job], check=True)
    return Path(job + ".dat")


def read_tip_displacements(dat_path) -> np.ndarray:
    """Return (n, 3) array of [ux, uy, uz] for printed nodes."""
    rows, in_block = [], False
    for line in Path(dat_path).read_text().splitlines():
        low = line.lower()
        if "displacements" in low:
            in_block = True
            continue
        if in_block:
            parts = line.split()
            if len(parts) == 4:
                try:
                    rows.append([float(p) for p in parts[1:]])
                    continue
                except ValueError:
                    pass
            if rows and not line.strip():
                break
    if not rows:
        raise ValueError(f"No displacement block found in {dat_path}")
    return np.array(rows)
