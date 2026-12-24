"""N4, Chapter 12, fig:pbt-transversal. Transversals of the van der Pol system with mu = 0.2.

(a) A flow box: the segment L through z = (1, 1) in the direction (1, 1)/sqrt 2, perpendicular to f(z) = (1, -1).
The program checks that n . f > 0 on the closed segment, with n = f(z)/|f(z)|. Through seven points of L the orbit
pieces for |t| <= 0.45 are drawn, and arrows of f at the points.
(b) The orbit from (0.3, 0) and its crossings with the positive x axis, by the return map of pbtkit
(alg:pbt-poincare-map). The program checks that the crossings increase and that they are 0.548, 0.941, 1.409 and
1.759 to three places.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame
from pbtkit import crossings, solve, vdp

from mhb.figlib import WIDE, figure, style

F = vdp(0.2)
Z = np.array([1.0, 1.0])
N = F(Z) / np.linalg.norm(F(Z))
V = np.array([1.0, 1.0]) / math.sqrt(2)
assert abs(N @ V) < 1e-12
SS = np.linspace(-0.6, 0.6, 7)
assert all(N @ F(Z + s * V) > 0 for s in np.linspace(-0.6, 0.6, 121))
PIECES = [np.vstack([solve(F, Z + s * V, -0.45, 90)[::-1], solve(F, Z + s * V, 0.45, 90)[1:]]) for s in SS]

QS, ORB = crossings(F, (0, 0), (1, 0), 0.3, 0.005, 5)
assert all(a < b for a, b in zip(QS, QS[1:]))
assert np.allclose(QS[1:5], (0.548, 0.941, 1.409, 1.759), atol=1e-3), QS

ALT = ("Two panels. Left: an accent segment slanting up to the right, with short black arrows at seven of its points "
       "all pointing down and to the right across it, and seven grey curves crossing it in the same direction. "
       "Right: a grey orbit spirals out clockwise from near the origin, and accent dots mark where it crosses the "
       "positive horizontal axis, further out each time.")


@figure("n4-pbt-transversal", size=(WIDE, 2.4), panels=2, share=False, alt=ALT)
def transversal(a, b):
    box = (0.0, 2.2, -0.1, 2.1)
    a.view(*box)
    a.caption = "a flow box"
    for P in PIECES:
        draw_orbit(a, P, box, at=0.8, color="muted")
    ends = Z - 0.6 * V, Z + 0.6 * V
    a.segment(tuple(ends[0]), tuple(ends[1]), color="accent", width=style.CURVE)
    for s in SS:
        p = Z + s * V
        a.arrow(tuple(p), tuple(p + 0.28 * F(p) / np.linalg.norm(F(p))), color="ink", width=style.VECTOR)
    a.point(tuple(Z), "z", pos="above left", color="ink", r=1.8, halo=True)
    a.label(tuple(ends[1]), "L", pos="above", color="accent", size="footnotesize", halo=True)

    box = (-2.4, 2.4, -2.4, 2.4)
    frame(b, *box)
    b.caption = "monotone crossings"
    draw_orbit(b, ORB[::5], box, at=0.5, color="muted")
    b.segment((0.05, 0), (2.3, 0), color="accent", width=style.CURVE)
    for k, q in enumerate(QS[1:5], start=1):
        b.point((q, 0), color="accent", r=1.8)
        b.label((q, 0), f"q_{k}", pos="below" if k % 2 else "above", size="scriptsize", halo=True, gap=3)
    b.point((0, 0), color="ink", r=1.8)
