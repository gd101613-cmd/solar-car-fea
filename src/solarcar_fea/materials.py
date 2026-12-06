"""Material database loader. Units: SI (Pa, kg/m^3)."""
from pathlib import Path
import yaml

DEFAULT_DB = Path(__file__).resolve().parents[2] / "materials" / "materials.yaml"


def load_materials(path=DEFAULT_DB) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_material(name: str, path=DEFAULT_DB) -> dict:
    db = load_materials(path)
    if name not in db:
        raise KeyError(f"Unknown material '{name}'. Available: {', '.join(db)}")
    # PyYAML reads values like "68.9e9" as strings, so convert numerics explicitly.
    mat = dict(db[name])
    for key in ("E", "nu", "density", "yield_strength"):
        if key in mat:
            mat[key] = float(mat[key])
    return mat
