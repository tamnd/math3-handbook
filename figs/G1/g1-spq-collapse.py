"""G1, Chapter 3, fig:spq-collapse. Collapsing the boundary circle of the disc to a point gives the sphere.

The map g(r, theta) = (sin(pi r) cos theta, sin(pi r) sin theta, -cos(pi r)) sends the closed unit disc onto the unit
sphere S^2. It sends the centre to the south pole, each circle r = const < 1 to a circle of latitude, and the whole
boundary circle r = 1 to the north pole, and it is injective on the open disc. So g is constant exactly on the classes
of D^2 / S^1, and g induces a homeomorphism D^2 / S^1 -> S^2. The program checks these facts on a grid.
"""

import math

import numpy as np
from spqkit import sphere, surface

from mhb.figlib import FULL, figure

S = sphere(1.0)


def g(r, th):
    return S(th, math.pi * r)


for th in np.linspace(0, 2 * math.pi, 13):
    assert np.allclose(g(1.0, th), (0, 0, 1)) and np.allclose(g(0.0, th), (0, 0, -1))
inner = [(r, th) for r in np.linspace(0.1, 0.9, 9) for th in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
img = [g(r, th) for r, th in inner]
assert min(np.linalg.norm(p - q) for i, p in enumerate(img) for q in img[i + 1:]) > 1e-3
RADII = (0.25, 0.5, 0.75)
ALT = ("Two panels. (a) A disc with a thick boundary circle and three thin circles round its centre. (b) A shaded "
       "sphere with three thin circles of latitude, the images of the three circles; the thick boundary circle has "
       "become the single point N at the top, the north pole, marked with a dot.")


@figure("g1-spq-collapse", size=(FULL, 2.0), panels=2, view=(-60, 18), alt=ALT)
def collapse(a, b):
    a.view(-1.5, 1.5, -1.25, 1.25)
    a.circle((0, 0), 1.0, color="accent", width=1.6, fill="accent!12")
    for rr in RADII:
        a.circle((0, 0), rr, color="ink", width=0.6)
    a.point((0, 0), r=1.3)
    a.label((0.71, 0.71), "S^1", pos="above right", color="accent", size="footnotesize", gap=2)
    a.label((0, -1.0), "D^2", pos="below", size="footnotesize", gap=3)
    ts = np.linspace(0, 2 * math.pi, 181)
    lats = [([g(rr, t) * 1.01 for t in ts], {"color": "ink", "width": 0.6}) for rr in RADII]
    surface(b, S, 0, 2 * math.pi, 0, math.pi, 36, 18, inside=lambda m: np.zeros(3), curves=lats, hi=0.92, lo=0.35,
            bias=0.03)
    b.point((0, 0, 1), r=2.0, color="accent")
    b.label((0, 0, 1), "N", pos="above", color="accent", size="footnotesize", gap=3)
