"""G3, Chapter 6, fig:gcv-torus.

Left: the torus x(u, v) = ((A + R cos v) cos u, (A + R cos v) sin u, R sin v) with A = 2 and R = 0.8, with the outer
half (K > 0) and the inner half (K < 0) in two colours. Right: over -pi <= v <= pi, the Gauss curvature
K = cos v / (R (A + R cos v)) (solid) and the density cos v of K dA = K sqrt(EG - F^2) du dv (shaded). The shaded
areas above and below the axis are equal, so the total curvature of the torus is 0 (prop:gcv-torus-total).

The method: the program integrates K sqrt(EG - F^2) over the outer and the inner half by the midpoint rule, with
sqrt(EG - F^2) = R (A + R cos v), and checks the values 4 pi and -4 pi.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8


def torus(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


def gauss_k(v):
    return math.cos(v) / (R * (A + R * math.cos(v)))


n = 2000
dv = math.pi / n
outer = sum(gauss_k(-math.pi / 2 + (i + 0.5) * dv) * R * (A + R * math.cos(-math.pi / 2 + (i + 0.5) * dv))
            for i in range(n)) * dv * 2 * math.pi
inner = sum(gauss_k(math.pi / 2 + (i + 0.5) * dv) * R * (A + R * math.cos(math.pi / 2 + (i + 0.5) * dv))
            for i in range(n)) * dv * 2 * math.pi
assert abs(outer - 4 * math.pi) < 1e-5 and abs(inner + 4 * math.pi) < 1e-5
ALT = ("Two panels. Left: a torus seen from above at an angle, its outer half in one colour and its inner half, "
       "around the hole, in another. Right: a graph over v from minus pi to pi. A solid curve is high in the middle "
       "and dips below the axis toward both ends, deeper than it rises; the area between a cosine wave and the axis "
       "is shaded, with equal areas above and below the axis; in the middle the cosine wave is higher than the solid "
       "curve.")


@figure("g3-gcv-torus", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), share=False, view=(-60, 35), alt=ALT)
def torus_fig(a, b):
    s = Scene(a)
    s.surface(grid(torus, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 72, 18), color="series1", edge="series1",
              width=0.03, k=(0.3, 0.8))
    s.surface(grid(torus, 0, 2 * math.pi, math.pi / 2, 3 * math.pi / 2, 72, 18), color="series2", edge="series2",
              width=0.03, k=(0.3, 0.8))
    s.draw()
    b.camera = None
    b.region([(-math.pi / 2, 0)] + [(v, math.cos(v)) for v in np.linspace(-math.pi / 2, math.pi / 2, 61)]
             + [(math.pi / 2, 0)], color="series1", k=0.75)
    b.region([(-math.pi, 0)] + [(v, math.cos(v)) for v in np.linspace(-math.pi, -math.pi / 2, 31)], color="series2",
             k=0.75)
    b.region([(math.pi / 2, 0)] + [(v, math.cos(v)) for v in np.linspace(math.pi / 2, math.pi, 31)]
             + [(math.pi, 0)], color="series2", k=0.75)
    b.axes(-math.pi, math.pi, -1.15, 1.0, xlabel="v", ylabel="", xticks=[-math.pi, -math.pi / 2, math.pi / 2, math.pi],
           xticklabels=[r"-\pi", r"-\pi/2", r"\pi/2", r"\pi"], yticks=[-1, 1], zero="")
    b.function(gauss_k, -math.pi, math.pi, color="ink", width=0.9)
    b.label((2.5, gauss_k(2.5)), "K", pos="below left", size="footnotesize")
    b.label((-1.0, math.cos(-1.0)), r"\cos v", pos="above left", size="footnotesize")
