"""G8, Chapter 1, fig:rmet-opening.

Left: the torus of revolution with the radii A = 2 and R = 0.8, with K = cos v/(R (A + R cos v)). The faces with K > 0
(the outer half) and with K < 0 (the inner half) have two colours, and a face is darker where |K| is larger. Right:
the square [0, 2 pi]^2 with opposite sides glued, which carries the metric du^2 + dv^2 of the torus in R^4, with K = 0
at each point, and the closed straight line v = 2u + 1, in the pieces that the gluing joins.

The program checks that K goes from -1/0.96 = -1.0417 at v = pi to 1/2.24 = 0.4464 at v = 0, that the map
(u, v) -> (cos u, sin u, cos v, sin v) keeps the length of tangent vectors, and that the line closes.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene, grid, torus

A, R = 2.0, 0.8
NU, NV = 60, 28


def gauss_k(v):
    return math.cos(v) / (R * (A + R * math.cos(v)))


KS = [gauss_k(v) for v in np.linspace(0, 2 * math.pi, 721)]
assert abs(max(KS) - 0.4464) < 5e-5 and abs(min(KS) + 1.0417) < 5e-5
rng = np.random.default_rng(1)
for _ in range(50):
    u, v, a, b = rng.uniform(-3, 3, 4)
    d = np.array([-math.sin(u) * a, math.cos(u) * a, -math.sin(v) * b, math.cos(v) * b])
    assert abs(d @ d - a * a - b * b) < 1e-12

T = 2 * math.pi
# the pieces of the line v = 2u + 1 modulo 2 pi in the square
CUTS = [0.0, (T - 1) / 2, (2 * T - 1) / 2, T]
PIECES = []
for i in range(3):
    PIECES.append([(CUTS[i], 2 * CUTS[i] + 1 - i * T), (CUTS[i + 1], 2 * CUTS[i + 1] + 1 - i * T)])
assert abs(PIECES[0][0][1] - PIECES[2][1][1] + 0.0) < 1e-12
assert all(-1e-9 <= y <= T + 1e-9 for p in PIECES for _, y in p)
ALT = ("Two panels. On the left, a torus seen from above at an angle, with its outer half in one colour and its inner "
       "half, around the hole, in another colour that is darker at the hole. On the right, a square with arrows that "
       "pair its opposite sides, and three parallel straight pieces of a closed line.")


def face(i, j):
    k = gauss_k((j + 0.5) * T / NV)
    return ("series1", 0.92 - 0.5 * k / max(KS)) if k > 0 else ("series2", 0.92 - 0.62 * k / min(KS))


@figure("g8-rmet-opening", size=(FULL, 2.1), panels=2, ratios=(1.5, 1.0), share=False, view=(-60, 38), alt=ALT)
def opening(a, b):
    s = Scene(a)
    s.surface(grid(lambda u, v: torus(u, v, A, R), 0, T, 0, T, NU, NV), edge="muted", width=0.03, colors=face)
    s.draw()
    a.label((A + R, 0, 0), "K > 0", pos="right", size="footnotesize", color="series1", gap=4)
    a.label((0, 0, 0), "K < 0", pos="center", size="footnotesize", color="series2")
    b.camera = None
    b.region([(0, 0), (T, 0), (T, T), (0, T)], color="light", k=0.75)
    b.path([(0, 0), (T, 0), (T, T), (0, T)], color="ink", width=0.7, closed=True)
    m = T / 2
    for y in (0, T):
        b.arrow((m - 0.3, y), (m + 0.25, y), width=0.7)
    for x in (0, T):
        b.arrow((x, m - 0.3), (x, m + 0.25), width=0.7)
        b.arrow((x, m - 0.75), (x, m - 0.2), width=0.7)
    for p, q in PIECES:
        b.segment(p, q, color="series3", width=1.0)
    b.label((m, 0), "u", pos="below", size="footnotesize", gap=4)
    b.label((0, m), "v", pos="left", size="footnotesize", gap=4)
    b.label((T * 0.80, T * 0.2), "K = 0", pos="center", size="footnotesize")
