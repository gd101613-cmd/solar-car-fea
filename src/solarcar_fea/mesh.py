"""Structured hexahedral mesh generator (no external mesher needed).

First version supports a rectangular beam, which doubles as the validation case.
Gmsh-based meshing of real chassis geometry is on the roadmap.
"""
from dataclasses import dataclass
import numpy as np


@dataclass
class BeamMesh:
    nodes: np.ndarray      # (N, 3) float, metres
    elements: np.ndarray   # (M, 8) int, 1-based node ids
    fixed: np.ndarray      # node ids on x = 0
    tip: np.ndarray        # node ids on x = L


def beam_mesh(length, width, height, nx=20, ny=2, nz=2) -> BeamMesh:
    """Cantilever beam along +x, clamped face at x=0, loaded face at x=length."""
    xs = np.linspace(0.0, length, nx + 1)
    ys = np.linspace(0.0, width, ny + 1)
    zs = np.linspace(0.0, height, nz + 1)

    def nid(i, j, k):
        return 1 + i + (nx + 1) * (j + (ny + 1) * k)

    nodes = np.array([[x, y, z] for z in zs for y in ys for x in xs])
    elems = []
    for k in range(nz):
        for j in range(ny):
            for i in range(nx):
                elems.append([
                    nid(i, j, k), nid(i + 1, j, k),
                    nid(i + 1, j + 1, k), nid(i, j + 1, k),
                    nid(i, j, k + 1), nid(i + 1, j, k + 1),
                    nid(i + 1, j + 1, k + 1), nid(i, j + 1, k + 1),
                ])
    fixed = np.array([nid(0, j, k) for k in range(nz + 1) for j in range(ny + 1)])
    tip = np.array([nid(nx, j, k) for k in range(nz + 1) for j in range(ny + 1)])
    return BeamMesh(nodes, np.array(elems), fixed, tip)
