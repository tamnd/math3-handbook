"""G5, Chapter 1, fig:htpy-cone-suspension. The cone and the suspension of a circle.

(a) The cone C S^1: the circles S^1 x {t} for t = 0, 1/5, ..., 4/5, drawn with radius 1 - t at height t, shrink to
the apex at t = 1. Eight segments join the bottom circle to the apex. (b) The suspension S S^1: the circles S^1 x {t}
for t = -4/5, ..., 4/5, with radius sqrt(1 - t^2) at height t, lie on the unit sphere, and the two ends t = 1 and
t = -1 are the poles. The program checks that every drawn point of (b) is at distance 1 from the centre, which is the
map g of the proof of prop:htpy-suspension-sphere, and that the circles of (a) reach radius 0 at t = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

US = np.linspace(0, 2 * math.pi, 121)
CONE_T = [k / 5 for k in range(5)]
SUSP_T = [k / 5 for k in range(-4, 5)]


def cone(u, t):
    return np.array([(1 - t) * math.cos(u), (1 - t) * math.sin(u), 1.4 * t])


def g(u, t):
    r = math.sqrt(1 - t * t)
    return np.array([r * math.cos(u), r * math.sin(u), t])


assert np.allclose(cone(0.7, 1.0), cone(2.1, 1.0))
assert all(abs(np.linalg.norm(g(u, t)) - 1) < 1e-12 for u in US for t in SUSP_T + [-1, 1])
assert len(SUSP_T) == 9 and len(CONE_T) == 5

ALT = ("Two pictures in space. On the left a cone: stacked circles get smaller toward a point at the top. On the "
       "right a sphere drawn as nine circles of latitude between a north pole and a south pole.")


@figure("g5-htpy-cone-suspension", size=(FULL * 0.8, 2.2), panels=2, view=(-60, 18), alt=ALT)
def plot(a, b):
    for t in CONE_T:
        a.path([cone(u, t) for u in US], color="accent" if t == 0 else "muted", width=1.0 if t == 0 else 0.6)
    for k in range(8):
        u = 2 * math.pi * k / 8
        a.path([cone(u, 0), cone(u, 1)], color="muted", width=0.35)
    a.point(cone(0, 1), r=1.6)
    a.label(cone(0, 1), r"\text{apex}", pos="above", size="footnotesize")
    a.label(cone(-math.pi / 2, 0), r"S^1 \times \{ 0 \}", pos="below", size="footnotesize")
    for t in SUSP_T:
        b.path([g(u, t) for u in US], color="accent" if t == 0 else "muted", width=1.0 if t == 0 else 0.6)
    for k in range(8):
        u = 2 * math.pi * k / 8
        b.path([g(u, math.sin(v)) for v in np.linspace(-math.pi / 2, math.pi / 2, 61)], color="muted", width=0.35)
    b.point(g(0, 1), r=1.6)
    b.point(g(0, -1), r=1.6)
    b.label(g(0, 1), "t = 1", pos="above", size="footnotesize")
    b.label(g(0, -1), "t = -1", pos="below", size="footnotesize")
