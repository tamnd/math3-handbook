"""G3, Chapter 10, fig:ggb-genus.

Closed surfaces of genus 0, 1, 2 and 3 (ggbkit.genus_surface): the unit sphere, and for g >= 1 the smooth union of
g tori with the radii 1 and 0.38 in a row. Each is a closed triangle mesh of the implicit surface f = 0 by marching
tetrahedra. The triangles on the inner wall of a hole, nearer to the axis of their torus than 1 - r/2, form a band
around the hole, a handle, and are drawn darker. Under each surface: g, chi = 2 - 2g and the total curvature
4 pi (1 - g) (prop:ggb-genus-chi).

The method: the program checks that each mesh is closed, that V - E + F = 2 - 2g, that the angle defects add up to
2 pi (V - E + F), and that removing the bands leaves a surface with V - E + F = 2 - 2g, a sphere with 2g holes, since
each band is a cylinder with chi = 0.
"""

import math

import numpy as np

from g3kit import Scene
from ggbkit import closed, defects, draw_mesh, euler, genus_surface, implicit_mesh
from mhb.figlib import FULL, figure

R, r = 1.0, 0.38


def in_band(c, g):
    return any(math.hypot(c[0] - 2 * R * j, c[1]) < R - r / 2 for j in range(g))


MESHES = []
for g, h in ((0, 0.45), (1, 0.36), (2, 0.36), (3, 0.36)):
    f, box = genus_surface(g, R, r)
    V, T = implicit_mesh(f, box, h)
    chi = euler(V, T)
    assert closed(T) and chi == 2 - 2 * g
    assert abs(defects(V, T).sum() - 2 * math.pi * chi) < 1e-9
    band = np.array([in_band(V[t].mean(axis=0), g) for t in T], bool)
    rest = T[~band]
    used = np.unique(rest)
    ed = {tuple(sorted((int(t[i]), int(t[(i + 1) % 3])))) for t in rest for i in range(3)}
    assert len(used) - len(ed) + len(rest) == 2 - 2 * g
    MESHES.append((V, T, band, g))
ALT = ("Four shaded closed surfaces in a row: a sphere, a torus, a surface with two holes and a surface with three "
       "holes in a line. On each surface with holes, a darker band goes around the inner wall of each hole. Under "
       "them: g = 0 with chi = 2 and total curvature 4 pi, g = 1 with chi = 0 and 0, g = 2 with chi = -2 and -4 pi, "
       "g = 3 with chi = -4 and -8 pi.")
TOTAL = [r"4\pi", "0", r"-4\pi", r"-8\pi"]


@figure("g3-ggb-genus", size=(FULL, 3.0), panels=4, cols=2, ratios=(4.8, 6.8), view=(-80, 40), alt=ALT)
def genus(*axes):
    low = min(axes[0].camera.project(V)[:, 1].min() for V, _, _, _ in MESHES)
    for ax, (V, T, band, g), tot in zip(axes, MESHES, TOTAL):
        s = Scene(ax)
        draw_mesh(s, V, T[~band], color="series1", k=(0.45, 0.85), cull=True)
        if band.any():
            draw_mesh(s, V, T[band], color="series1", k=(0.0, 0.4), cull=True)
        s.draw()
        P = ax.camera.project(V)
        x = P[:, 0].mean()
        ax.label((x, low - 0.35), rf"g = {g},\quad \chi = {2 - 2 * g},\quad \iint K\,dA = {tot}", pos="center",
                 size="footnotesize")
