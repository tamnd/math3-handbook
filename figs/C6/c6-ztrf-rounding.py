"""C6, Chapter 5, fig:ztrf-rounding. The poles of a filter of order 8 after its coefficients are rounded.

The filter is the Chebyshev low-pass filter of the text: order 8, edge 0.05 pi, 0.5 dB. The program computes the poles,
rounds the coefficients to four decimals in the direct form and in the sections, and checks the largest moduli 0.9932
and 1.1839, the three poles outside the circle, and the pole at 1."""

import math

import numpy as np

from mhb.figlib import FULL, figure

from _ltis import Ax
from _ztrf import at, cross, roots

EDGE = math.tan(0.025 * math.pi)
E = math.sqrt(10**0.05 - 1)
MU = math.asinh(1 / E) / 8
S = [EDGE * complex(-math.sinh(MU) * math.sin(t), math.cosh(MU) * math.cos(t))
     for t in [(2 * k - 1) * math.pi / 16 for k in range(1, 9)]]
POLES = [(1 + s) / (1 - s) for s in S]
EXACT = [-v for v in np.poly(POLES).real[1:]]
SECTIONS = [(2 * p.real, -abs(p) ** 2) for p in POLES[:4]]
DIRECT = roots([round(v, 4) for v in EXACT])
SECOND = [q for s in SECTIONS for q in roots([round(v, 4) for v in s])]

assert abs(E - 0.34931) < 5e-6 and abs(max(map(abs, POLES)) - 0.9932) < 5e-5
assert abs(max(map(abs, DIRECT)) - 1.1839) < 5e-5 and abs(max(map(abs, SECOND)) - 0.9932) < 5e-5
assert sum(abs(q) > 1 + 1e-6 for q in DIRECT) == 3 and min(abs(q - 1) for q in DIRECT) < 1e-6
assert sum(round(1e4 * v) for v in EXACT) == 10000
assert max(min(abs(q - p) for p in POLES) for q in SECOND) < 0.002

ALT = ("Two plots of the plane near 1 with a part of the unit circle. In both, eight small circles lie on a steep "
       "curve just inside the unit circle. On the left the eight crosses are far from them: three lie outside the unit "
       "circle, one is at 1, and four are inside. On the right each cross lies in one of the small circles.")


@figure("c6-ztrf-rounding", size=(FULL, 2.45), panels=2, aspect="equal", alt=ALT)
def rounding(cs):
    w, ht = 2.25, 1.95
    k = 0.66 / ht
    for c, got, words in zip(cs, (DIRECT, SECOND), ("the direct form", "the sections")):
        c.view(-0.12, 2.5, -0.12, 2.16)
        ax = Ax(c, (0.62, 0.62 + w * k), (-0.33, 0.33), w, ht, origin=(0.7, 0), over=0.08,
                xticks=[(0.8, "0.8"), (1.2, "1.2")], yticks=[(-0.2, "-0.2"), (0.2, "0.2")])
        ax.curve([(math.cos(t), math.sin(t)) for t in np.linspace(-0.336, 0.336, 60)], color="muted", width=0.9)
        for p in POLES:
            c.point(at(ax, p), hollow=True, color="accent", r=2.4)
        for q in got:
            cross(c, at(ax, q), s=0.035)
        c.label(ax(1, 0), "1", pos="below right", size="scriptsize")
        c.caption = words
