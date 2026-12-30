"""C13, Chapter 1, fig:mcin-error-decay. The error against n on log scales for the integrand prod_j e^(x_j)/(e - 1)
on [0, 1]^d. The lines are the root mean square errors sigma_d/sqrt(n) of Monte Carlo, with sigma_d^2 = A^d - 1 and
A = (e^2 - 1)/(2 (e - 1)^2) = 1.081977, for d = 1, 2, 10. The marks are the exact errors 1 - (h/sinh h)^d of the product
midpoint rule with k^d nodes, h = 1/(2k), computed from the series of sinh(h)/h - 1 so that no digits are lost.
Checked: A = 1.081977; the midpoint errors agree with the table of Section 1.1 (4.2e-6 for d = 1 at n = 10^2, 8.3e-6
for d = 2 at n = 10^4, 4.5e-2 for d = 10 at n = 3^10); the fitted slopes are -2, -1 and -1/5 within 0.05."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

E = math.e
A = (E * E - 1) / (2 * (E - 1) ** 2)
assert abs(A - 1.081977) < 1e-6


def sigma(d):
    return math.sqrt(A ** d - 1)


def midpoint_error(d, k):
    h = 1 / (2 * k)
    s, term = 0.0, 1.0
    for j in range(1, 12):
        term *= h * h / ((2 * j) * (2 * j + 1))
        s += term
    return -math.expm1(-d * math.log1p(s))


assert abs(midpoint_error(1, 100) - 4.2e-6) < 0.05e-6
assert abs(midpoint_error(2, 100) - 8.3e-6) < 0.05e-6
assert abs(midpoint_error(10, 3) - 4.5e-2) < 0.05e-2

KS = {1: [round(10 ** (j / 2)) for j in range(0, 13)], 2: [round(10 ** (j / 2)) for j in range(0, 7)],
      10: [1, 2, 3, 4]}
MARKS = {d: [(d * math.log10(k), math.log10(midpoint_error(d, k))) for k in ks] for d, ks in KS.items()}
for d, want in ((1, -2.0), (2, -1.0), (10, -0.2)):
    x0, y0 = MARKS[d][-2]
    x1, y1 = MARKS[d][-1]
    assert abs((y1 - y0) / (x1 - x0) - want) < 0.05, d
COLORS = {1: "series1", 2: "series2", 10: "series3"}

ALT = ("A log-log plot of the error against n from 1 to a million. Three parallel straight lines of slope minus one "
       "half are the Monte Carlo errors for d = 1, 2 and 10, the line for d = 10 the highest. Marked points show the "
       "midpoint rule: for d = 1 they fall steeply to 10 to the minus 13, for d = 2 with slope minus one, and for "
       "d = 10 they stay near 10 to the minus 1 and cross above the Monte Carlo line.")


@figure("c13-mcin-error-decay", size=(FULL, 3.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 6.2, -14, 0.5, xlabel="n", ylabel=r"\text{error}", xticks=range(7),
           xticklabels=[f"10^{{{j}}}" for j in range(7)], yticks=range(-14, 1, 2),
           yticklabels=[f"10^{{{j}}}" for j in range(-14, 1, 2)], origin=(0, -14), over=0.2)
    for d in (1, 2, 10):
        xs = np.linspace(0, 6.2, 2)
        c.curve(np.c_[xs, math.log10(sigma(d)) - xs / 2], color=COLORS[d], dash="solid")
        c.polyline(MARKS[d], color=COLORS[d], width=style.CTRL, dash="dashed")
        for p in MARKS[d]:
            c.point(p, color=COLORS[d], r=1.6)
    c.label((6.2, math.log10(sigma(10)) - 3.1), r"\text{MC}, d = 10", pos="above left", color=COLORS[10],
            size="footnotesize")
    c.label((6.2, math.log10(sigma(2)) - 3.1), r"\text{MC}, d = 2", pos="right", color=COLORS[2],
            size="footnotesize")
    c.label((6.2, math.log10(sigma(1)) - 3.1), r"\text{MC}, d = 1", pos="below left", color=COLORS[1],
            size="footnotesize")
    c.label(MARKS[1][7], r"\text{midpoint}, d = 1", pos="left", color=COLORS[1], size="footnotesize")
    c.label(MARKS[2][-1], r"\text{midpoint}, d = 2", pos="below", color=COLORS[2], size="footnotesize")
    c.label(MARKS[10][2], r"\text{midpoint}, d = 10", pos="above", color=COLORS[10], size="footnotesize")
