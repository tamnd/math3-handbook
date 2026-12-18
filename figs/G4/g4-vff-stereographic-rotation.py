"""G4, Chapter 5, fig:vff-stereographic-rotation.

Two panels. (a) The rotation field X = (-y, x, 0) on S^2 at points of four circles of latitude. (b) Its image under
the stereographic chart phi_N(x, y, z) = (x, y) / (1 - z) of @eq:smf-stereographic: the field (-u^2, u^1) of the
plane, drawn at the images of the same points, with the images of the circles of latitude, which are circles about
0. The north pole, a zero of X, has no image; the south pole goes to the zero 0 of the plane field.

The program checks at each drawn point p that d(phi_N)_p X(p), computed by a central difference along the rotation
curve, equals (-u^2, u^1) at u = phi_N(p).
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation, sphere, stereo_north
from mhb.figlib import FULL, figure


def X(p):
    return np.array([-p[1], p[0], 0.0])


LATS = [math.radians(d) for d in (-50, -20, 10, 35)]
PTS = [sphere(u, v) for v in LATS for u in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
H = 1e-6
for p in PTS:
    d = (stereo_north(rotation([0, 0, 1], H) @ p) - stereo_north(rotation([0, 0, 1], -H) @ p)) / (2 * H)
    u = stereo_north(p)
    assert np.linalg.norm(d - np.array([-u[1], u[0]])) < 1e-8
S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
COL = ["series1", "series2", "series3", "series4"]
ALT = ("Two panels. On the left, a sphere with arrows around four horizontal circles, in four colours. On the "
       "right, four circles about the origin of a plane in the same four colours, with arrows going "
       "counterclockwise around each; the arrows are longer on the larger circles.")


@figure("g4-vff-stereographic-rotation", size=(FULL, 2.4), panels=2, view=(-60, 22), share=False, alt=ALT)
def stereographic_rotation(a, b):
    s = Scene(a)
    s.surface(S, color="muted", edge="muted", width=0.05, k=(0.7, 0.92))
    for k, v in enumerate(LATS):
        s.curve([sphere(u, v) * 1.005 for u in np.linspace(0, 2 * math.pi, 121)], color=COL[k], width=0.5)
        for u in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            p = sphere(u, v)
            s.arrow(p * 1.01, p * 1.01 + 0.3 * X(p), color=COL[k], width=0.7)
    s.draw()
    s = Scene(a)
    s.dot(np.array([0, 0, 1.01]), r=0.045)
    s.draw()
    a.label((0, 0, 1.02), "N", pos="above", size="footnotesize", gap=7)
    a.label((0, 0, -1.05), "S^2", pos="below", gap=8, halo=True)
    b.view(-2.3, 2.3, -2.3, 2.3)
    b.axes(-2, 2, -2, 2, xlabel="u^1", ylabel="", xticks=(), yticks=(), zero="")
    b.label((0, 2.1), "u^2", pos="right", gap=4)
    for k, v in enumerate(LATS):
        r = math.cos(v) / (1 - math.sin(v))
        b.circle((0, 0), r, color=COL[k], width=0.5)
        for u in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            q = stereo_north(sphere(u, v))
            b.arrow(q, q + 0.3 * np.array([-q[1], q[0]]), color=COL[k], width=0.7)
    b.point((0, 0), r=1.4)
