"""G12, Chapter 3, fig:gsub-slice.

(a) The slice exp V with |Y| < 0.06 across the line H of slope 2/3, the band V x H on the torus, and one coset gH. (b)
The quotient G/H, a circle, with the image of the slice.

The program checks that (u, v) -> 3v - 2u takes the point Y N + X D to Y sqrt 13, so that Y and Y' give one coset exactly
if they differ by a multiple of 1/sqrt 13, and that the slice is shorter than this.
"""

import math

import numpy as np

from g12gsubkit import D, GAP, N, coset, square, strands
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

V, YG = 0.06, 0.04
for y in np.linspace(-0.3, 0.3, 13):
    for x in (-1.0, 0.0, 0.7):
        u, v = y * N + x * D
        assert math.isclose(3 * v - 2 * u, y * math.sqrt(13), abs_tol=1e-9)
assert 2 * V < GAP and math.isclose(GAP * math.sqrt(13), 1)
ALT = ("On the left a square with parallel shaded bands. A solid line runs along the middle of each band, and a "
       "dashed line runs beside it. A thick short segment crosses the middle band at the center. On the right a "
       "circle with a thick arc on its right side, and the points eH and gH on the arc.")


@figure("g12-gsub-slice", size=(FULL, 2.45), panels=2, share=False, alt=ALT)
def slices(l, r):
    square(l, -0.5)
    for p in strands(-V, V):
        l.path(p, closed=True, color=None, fill=tint("accent", 0.8), layer=0)
    for p, q in coset(0.0):
        l.path([p, q], color="accent", width=1.0)
    for p, q in coset(YG):
        l.path([p, q], color="ink", width=0.6, dash="dashed")
    l.path([-V * N, V * N], color="ink", width=2.0)
    l.label(GAP / 2 * N + 0.06 * D, r"\exp V", pos="center", size="footnotesize")
    end = max((q for s in coset(0.0) for q in s if abs(np.dot(q, N)) < 1e-9), key=lambda q: q[0])
    l.label(end, "H", pos="right", gap=4, color="accent")
    r.circle((0, 0), 1.0, color="ink", width=0.8)
    a = 360 * V / GAP
    r.arc((0, 0), 1.0, -a, a, color="accent", width=2.6)
    r.point((1, 0), "eH", pos="right", gap=5)
    g = 2 * math.pi * YG / GAP
    r.point((math.cos(g), math.sin(g)), "gH", pos="above right", gap=4)
    r.label((-1, 0), "G/H", pos="right", gap=6)
