"""G3, Chapter 10, fig:ggb-opening.

Three closed surfaces: the unit sphere, a torus with the radii 1 and 0.38, and a surface of genus 2, the smooth union
of two such tori (ggbkit.genus_surface). Each is a closed triangle mesh of the implicit surface f = 0 by marching
tetrahedra. A triangle is drawn in the first colour where the Gauss curvature at its centre is positive, and in the
second colour where it is negative. Under each surface: chi and the total curvature 2 pi chi (thm:ggb-gauss-bonnet).

The method: the program checks that each mesh is closed and that V - E + F is 2, 0 and -2, and that the angle defects
add up to 2 pi (V - E + F) (thm:ggb-discrete-gauss-bonnet). The sign of K at a point comes from the gradient and the
Hessian of f (ggbkit.implicit_k).
"""

import math

import numpy as np

from g3kit import Scene
from ggbkit import closed, defects, draw_mesh, euler, genus_surface, implicit_k, implicit_mesh
from mhb.figlib import FULL, figure

MESHES = []
for g, h in ((0, 0.4), (1, 0.3), (2, 0.3)):
    f, box = genus_surface(g)
    V, T = implicit_mesh(f, box, h)
    chi = euler(V, T)
    assert closed(T) and chi == 2 - 2 * g
    assert abs(defects(V, T).sum() - 2 * math.pi * chi) < 1e-9
    signs = [implicit_k(f, V[t].mean(axis=0)) > 0 for t in T]
    MESHES.append((V, T, signs, chi))
ALT = ("Three shaded surfaces in a row: a sphere, a torus, and a surface with two holes like a pretzel. The sphere is "
       "all in one colour. The torus has this colour on its outer half and a second colour around its hole. The "
       "two-holed surface has the second colour around both holes and in the waist between them. Under them: chi = 2 with total "
       "curvature 4 pi, chi = 0 with 0, and chi = -2 with -4 pi.")
TEXT = [r"\chi = 2,\ \iint K\,dA = 4\pi", r"\chi = 0,\ \iint K\,dA = 0", r"\chi = -2,\ \iint K\,dA = -4\pi"]


@figure("g3-ggb-opening", size=(FULL, 1.9), panels=3, ratios=(0.8, 1.0, 1.5), view=(-75, 35), alt=ALT)
def opening(*axes):
    low = min(axes[0].camera.project(V)[:, 1].min() for V, _, _, _ in MESHES) - 0.3
    for ax, (V, T, signs, chi), text in zip(axes, MESHES, TEXT):
        s = Scene(ax)
        draw_mesh(s, V, T, colors=["series1" if p else "series2" for p in signs], k=(0.35, 0.85), cull=True)
        s.draw()
        ax.label((ax.camera.project(V)[:, 0].mean(), low), text, pos="center", size="footnotesize")
