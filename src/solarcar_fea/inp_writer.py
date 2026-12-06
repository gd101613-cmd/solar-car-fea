"""Write a CalculiX (.inp) static analysis input file."""
import numpy as np


def write_inp(path, mesh, material, tip_load_z, title="solar-car-fea cantilever"):
    """Cantilever static case.

    tip_load_z: total force in N applied in z on the tip face (negative = down),
    split equally over the tip nodes.
    """
    lines = [f"** {title}", "*NODE"]
    for i, (x, y, z) in enumerate(mesh.nodes, start=1):
        lines.append(f"{i}, {x:.9g}, {y:.9g}, {z:.9g}")
    lines.append("*ELEMENT, TYPE=C3D8I, ELSET=EALL")
    for i, conn in enumerate(mesh.elements, start=1):
        lines.append(f"{i}, " + ", ".join(str(n) for n in conn))

    for name, ids in (("FIXED", mesh.fixed), ("TIP", mesh.tip)):
        lines.append(f"*NSET, NSET={name}")
        for chunk in np.array_split(ids, max(1, len(ids) // 8 + 1)):
            if len(chunk):
                lines.append(", ".join(str(n) for n in chunk))

    lines += [
        "*MATERIAL, NAME=MAT",
        "*ELASTIC",
        f"{material['E']:.9g}, {material['nu']:.9g}",
        "*SOLID SECTION, ELSET=EALL, MATERIAL=MAT",
        "*STEP",
        "*STATIC",
        "*BOUNDARY",
        "FIXED, 1, 3",
        "*CLOAD",
        f"TIP, 3, {tip_load_z / len(mesh.tip):.9g}",
        "*NODE PRINT, NSET=TIP",
        "U",
        "*NODE FILE",
        "U",
        "*EL FILE",
        "S",
        "*END STEP",
    ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
