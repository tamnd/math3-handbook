"""G3, Chapter 1, fig:scv-rebuild.

Left: the unit speed curve with curvature kappa(s) = 2 + cos s and torsion tau(s) = sin s for 0 <= s <= 8 pi,
rebuilt from the origin with the standard frame by the classical Runge-Kutta method with 4000 steps and a repair of
the frame after each step (alg:scv-rebuild). The dots mark s = 2 pi k: the piece over each period is the image of
the one before under one proper rigid motion. Right: the drift max |F F^T - I| of the frame without repair, on a
base 10 logarithmic scale, for 0 <= s <= 200 and the steps h = 0.4, 0.2 and 0.1.

The method: the curve is that of examples/G3/frenet, computed by g3kit.rebuild. The program checks that the frame
stays orthonormal with repair, that halving h divides the final drift by about 2^4 = 16 or more, and that the four
periods are congruent: the distances between the marked points are those of an orbit of one rigid motion.
"""

import math

import numpy as np

from g3kit import drift, rebuild
from mhb.figlib import FULL, figure


def kap(s):
    return 2 + math.cos(s)


def tau(s):
    return math.sin(s)


L = 8 * math.pi
XS = rebuild(kap, tau, L, 4000)
assert max(drift(x) for x in XS) < 1e-12
P = XS[:, 0]
MARKS = [P[1000 * k] for k in range(5)]
# a rigid motion maps the k-th marked point to the (k+1)-th, so the distances between points one period apart agree
d1 = [np.linalg.norm(MARKS[k + 1] - MARKS[k]) for k in range(4)]
d2 = [np.linalg.norm(MARKS[k + 2] - MARKS[k]) for k in range(3)]
assert max(d1) - min(d1) < 1e-6 and max(d2) - min(d2) < 1e-6
LONG = 200.0
DRIFT = {}
for n in (500, 1000, 2000):
    xs = rebuild(kap, tau, LONG, n, fix=False)
    DRIFT[n] = [(LONG * i / n, max(drift(x), 1e-16)) for i, x in enumerate(xs)]
assert DRIFT[1000][-1][1] / DRIFT[2000][-1][1] > 16
SX, SY = 4 / LONG, 0.4          # page units per unit of s and per power of 10
ALT = ("Two panels. On the left, a long space curve that coils in loops, with dots at equal arc lengths; each "
       "stretch between two dots is a moved copy of the one before. On the right, three rising graphs of the "
       "drift of the frame against arc length on a logarithmic scale, for three step sizes: the larger the step, "
       "the faster the drift grows, up to about 1 for the largest step.")


@figure("g3-scv-rebuild", size=(FULL, 2.5), panels=2, view=(-60, 25), share=False, ratios=(1, 1.1), alt=ALT)
def rebuild_fig(left, right):
    left.path(P, color="accent", width=1.0)
    for m in MARKS:
        left.point(m, r=1.3)
    left.point(MARKS[0], r"s = 0", pos="below")
    right.axes(0, 4.1, -8 * SY, 0.5 * SY, xlabel="s", ylabel="", xticks=[1, 2, 3, 4],
               xticklabels=["50", "100", "150", "200"], yticks=[-6 * SY, -4 * SY, -2 * SY, 0],
               yticklabels=[r"10^{-6}", r"10^{-4}", r"10^{-2}", "1"], origin=(0, -8 * SY), zero="")
    for n, dash in ((500, "solid"), (1000, "dashed"), (2000, "dotted")):
        pts = [(SX * s, SY * max(math.log10(v), -8)) for s, v in DRIFT[n] if s > 0]
        right.path(pts, color="ink", width=0.9, dash=dash)
        s, v = DRIFT[n][-1]
        right.label((SX * s, SY * math.log10(v)), f"h = {LONG / n:g}", pos="right", size="footnotesize")
