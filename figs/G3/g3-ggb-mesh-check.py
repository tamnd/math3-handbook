"""G3, Chapter 10, fig:ggb-mesh-check.

The closed triangle meshes Slab(g), g = 0, 1, 2, 3, of examples/G3/mesh (ggbkit.slab): the surface of a solid made of
3 x (2g + 1) unit cubes without the g cubes (1, 2k + 1), which leaves g holes. Each square face is two triangles.
Corners with a positive angle defect get a dark dot, corners with a negative defect a light dot; the other vertices
have the defect 0. Under each mesh: V - E + F and the sum of the defects (alg:ggb-discrete).

The method: the program checks that each mesh is closed with V - E + F = 2 - 2g, that the defects add up to
2 pi (2 - 2g), that there are 8 positive defects pi/2 and 8g negative defects -pi/2, and it draws only the dots that
no triangle hides from the eye.
"""

import math

import numpy as np

from g3kit import Scene
from ggbkit import closed, defects, draw_mesh, euler, slab
from mhb.figlib import FULL, figure

MESHES = []
for g in range(4):
    V, T = slab(g)
    chi = euler(V, T)
    d = defects(V, T)
    assert closed(T) and chi == 2 - 2 * g and abs(d.sum() - 2 * math.pi * chi) < 1e-9
    assert np.allclose(d[d > 1e-9], math.pi / 2) and (d > 1e-9).sum() == 8
    assert np.allclose(d[d < -1e-9], -math.pi / 2) and (d < -1e-9).sum() == 8 * g
    MESHES.append((V, T, d, g))
ALT = ("Four flat solids made of cubes, seen from above at an angle, each drawn as a mesh of triangles: a bar of three "
       "cubes, and blocks with one, two and three square holes. Dark dots mark the eight outer corners, light dots the "
       "corners at the holes. Under them: V - E + F = 2 with sum 4 pi, 0 with 0, -2 with -4 pi, -4 with -8 pi.")
TOTAL = [r"4\pi", "0", r"-4\pi", r"-8\pi"]


def visible(V, T, i, eye):
    """True when the ray from the vertex i toward the eye meets no triangle that does not contain i."""
    p = V[i] + 1e-6 * eye
    for t in T:
        if i in t:
            continue
        a, b, c = V[t]
        e1, e2 = b - a, c - a
        h = np.cross(eye, e2)
        det = e1 @ h
        if abs(det) < 1e-12:
            continue
        s = p - a
        u = (s @ h) / det
        q = np.cross(s, e1)
        v = (eye @ q) / det
        if u < -1e-9 or v < -1e-9 or u + v > 1 + 1e-9:
            continue
        if (e2 @ q) / det > 1e-9:
            return False
    return True


@figure("g3-ggb-mesh-check", size=(FULL, 2.8), panels=4, cols=2, ratios=(5.0, 7.0), view=(-12, 55), alt=ALT)
def mesh_check(*axes):
    low = min(axes[0].camera.project(V)[:, 1].min() for V, _, _, _ in MESHES)
    for ax, (V, T, d, g), tot in zip(axes, MESHES, TOTAL):
        s = Scene(ax)
        draw_mesh(s, V, T, color="accent", edge="muted", width=0.25, k=(0.75, 0.95), cull=True)
        eye = ax.camera.eye
        for i in range(len(V)):
            if abs(d[i]) > 1e-9 and visible(V, T, i, eye):
                s.dot(V[i], r=0.13, color="ink" if d[i] > 0 else "muted", bias=0.2)
        s.draw()
        P = ax.camera.project(V)
        x = (P[:, 0].min() + P[:, 0].max()) / 2
        ax.label((x, low - 0.45), rf"V - E + F = {2 - 2 * g},\quad \textstyle\sum \delta = {tot}", pos="center",
                 size="footnotesize")
