"""G12, Chapter 3, fig:gsub-chart.

(a) The line H of slope 2/3 on the torus, in the square with the center e, and the neighborhood W = exp U_m exp U_h with
|Y| < 0.12 and |X| < 0.2. (b) W in the coordinates (Y, X).

The program checks that the strands of H have the distance 1/sqrt 13, by a search over the lattice points, and that only
Y = 0 is in H inside W.
"""

import math

import numpy as np

from g12gsubkit import D, GAP, N, coset, square
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

YM, XM = 0.12, 0.2
off = sorted({round(abs(float(np.dot((i, j), N))), 9) for i in range(-6, 7) for j in range(-6, 7)})
assert off[0] == 0 and math.isclose(off[1], GAP, abs_tol=1e-8) and YM < GAP and math.isclose(GAP, 0.277, abs_tol=5e-4)
for p, q in coset(0.0):
    assert abs(np.cross(np.append(q - p, 0), np.append(D, 0))[2]) < 1e-9
ALT = ("On the left a square with parallel segments, and a shaded rectangle around the center along one of them. On the "
       "right the rectangle by itself, cut by five horizontal lines. The middle one is thicker.")


def at(y, x):
    return y * N + x * D


@figure("g12-gsub-chart", size=(FULL, 2.45), panels=2, share=False, alt=ALT)
def chart(l, r):
    square(l, -0.5)
    l.path([at(-YM, -XM), at(-YM, XM), at(YM, XM), at(YM, -XM)], closed=True, color="ink", width=0.6,
           fill=tint("accent", 0.8))
    for y in (-0.08, -0.04, 0.04, 0.08):
        l.path([at(y, -XM), at(y, XM)], color="muted", width=0.4)
    for p, q in coset(0.0):
        l.path([p, q], color="accent", width=1.3)
    l.point((0, 0), r=2.0)
    l.path([at(0, 0.27), at(GAP, 0.27)], color="ink", width=0.8, arrow="<->")
    l.label(at(GAP / 2, 0.40), r"1/\sqrt{13}", pos="center", size="footnotesize")
    l.label(at(-YM, 0), "W", pos=-56, gap=5)
    l.label((-0.5, 0), "", pos="left")
    r.path([(-XM, -YM), (XM, -YM), (XM, YM), (-XM, YM)], closed=True, color="ink", width=0.6, fill=tint("accent", 0.8))
    for y in (-0.08, -0.04, 0.04, 0.08):
        r.path([(-XM, y), (XM, y)], color="muted", width=0.5)
    r.path([(-XM, 0), (XM, 0)], color="accent", width=1.6)
    r.label((XM, 0), "Y = 0", pos="right", gap=4, color="accent")
    r.label((XM, 0.08), "Y = c", pos="right", gap=4)
    r.point((0, 0), r=2.0)
    r.path([(0, YM), (0, YM + 0.045)], color="ink", width=0.6, arrow="->")
    r.label((0, YM + 0.045), r"Y \in \mathfrak{m}", pos="right", gap=4)
    r.path([(0, -YM - 0.025), (0.09, -YM - 0.025)], color="ink", width=0.6, arrow="->")
    r.label((0.09, -YM - 0.025), r"X \in \mathfrak{h}", pos="right", gap=4)
