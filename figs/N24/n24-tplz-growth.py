"""N24, Chapter 10, fig:tplz-growth. The numbers D_n / G^n for three symbols, with logarithmic scales on both axes.

The symbols are |1 - z|^2 with D_n = n + 1, 5/2 - z - 1/z with D_n / 2^n = (4/3)(1 - 2^{-2n-2}), and the jump
e^{i(t - pi)/2} with the coefficients 1/(pi (1/2 - k)). The program computes all determinants with numpy, checks the two
formulas and the values .45565, .22804 and .19176 of the table, and the slopes for large n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SIZES = [2 ** k for k in range(9)]


def dets(coefficient, g):
    out = []
    for n in SIZES:
        i = np.arange(n)
        m = np.vectorize(coefficient)(i[:, None] - i[None, :]).astype(float) / g
        out.append(float(np.linalg.det(m)))
    return out


ZERO = dets(lambda k: {0: 2.0, 1: -1.0}.get(abs(k), 0.0), 1.0)
SMOOTH = dets(lambda k: {0: 2.5, 1: -1.0}.get(abs(k), 0.0), 2.0)
JUMP = dets(lambda k: 1 / (math.pi * (0.5 - k)), 1.0)
for _n, _u, _v in zip(SIZES, ZERO, SMOOTH):
    assert abs(_u / (_n + 1) - 1) < 1e-9 and abs(_v / (4 / 3 * (1 - 2.0 ** (-2 * _n - 2))) - 1) < 1e-9
for _n, _v in ((4, .45565), (64, .22804), (128, .19176)):
    assert abs(JUMP[SIZES.index(_n)] - _v) < 5.1e-6
assert abs(math.log2(JUMP[8] / JUMP[7]) + 0.25) < 1e-4 and abs(math.log2(ZERO[8] / ZERO[7]) - 1) < 0.01

ALT = ("Three rows of dots over n = 1, 2, 4, up to 256, on logarithmic scales. The upper row rises from 2 to 257 and becomes a "
       "straight line of slope 1. The middle row is horizontal at 4/3, after the first dot at 1.25. The lower row falls from "
       "0.64 to 0.16 on a straight line of slope -1/4.")


@figure("n24-tplz-growth", size=(FULL * 0.8, 2.8), aspect="auto", alt=ALT)
def growth(c):
    c.axes(0, 8.6, -1, 2.6, xlabel="n", ylabel="D_n / G^n", xticks=list(range(9)), yticks=[-1, 0, 1, 2],
           xticklabels=[str(n) for n in SIZES], yticklabels=["0.1", "1", "10", "100"], over=0.3, zero="", origin=(0, -1))
    for v, col, name, where in ((ZERO, "series1", "|1 - z|^2", "above left"),
                                (SMOOTH, "series2", r"\frac52 - z - \frac1z", "above"),
                                (JUMP, "series3", r"e^{i(\theta - \pi)/2}", "above")):
        pts = [(k, math.log10(x)) for k, x in enumerate(v)]
        c.polyline(pts, color=col, width=0.6)
        c.points(pts, color=col, r=1.9)
        c.label(pts[6 if v is not ZERO else 5], name, pos=where, size="footnotesize", color=col, gap=5)
