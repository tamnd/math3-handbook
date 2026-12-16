"""C1, Chapter 4, fig:bap-norms. The errors of the best lines for e^x on [-1, 1] in three norms.

- max norm: the Remez line 1.2643 + 1.1752 x, with error 0.2788 at -1, 0.1614 and 1 (alternating signs);
- 2-norm: the projection onto the Legendre polynomials P_0, P_1: sinh 1 + (3/e) x, max error 0.4394;
- 1-norm: the line through the values at -1/2 and 1/2 (the zeros of U_2; e^x - p changes sign exactly there), with
  max error 0.5485. The program checks these numbers, and that each line wins in its own norm by comparing the
  three norms of the three errors.
"""

import math

import numpy as np

from _bap import remez
from mhb.figlib import FULL, figure, style

T = np.linspace(-1, 1, 20001)
C, E, MX, REF = remez(np.exp, 1, rel=1e-12)
LINES = {
    "max": (C[0], C[1]),
    "2": (math.sinh(1), 3 / math.e),
    "1": ((math.exp(0.5) + math.exp(-0.5)) / 2, math.exp(0.5) - math.exp(-0.5)),
}
ERR = {k: np.exp(T) - (a + b * T) for k, (a, b) in LINES.items()}
NORM = {"max": lambda e: np.abs(e).max(), "2": lambda e: math.sqrt(np.trapezoid(e * e, T)),
        "1": lambda e: np.trapezoid(np.abs(e), T)}
for k in NORM:
    assert all(NORM[k](ERR[k]) <= NORM[k](ERR[j]) + 1e-9 for j in NORM)
assert abs(MX - 0.2788) < 1e-4 and abs(NORM["max"](ERR["2"]) - 0.4394) < 1e-4
assert abs(NORM["max"](ERR["1"]) - 0.5485) < 1e-4 and abs(REF[1] - 0.1614) < 1e-4

ALT = ("A plot over x from -1 to 1 of three error curves, each shaped like a U that is lower in the middle. The "
       "accent curve, of the best line in the max norm, stays between -0.28 and 0.28 and touches these values three "
       "times, at the three dots. The black curve, of the least squares line, reaches 0.44 at x = 1. "
       "The dashed curve, of the best line in the 1-norm, crosses zero at -1/2 and 1/2 and reaches 0.55 at x = 1.")


@figure("c1-bap-norms", size=(FULL, 2.1), aspect="auto", alt=ALT)
def norms(c):
    c.axes(-1, 1, -0.4, 0.6, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-0.25, 0, 0.25, 0.5],
           origin=(-1, -0.4), zero="", over=0.06, grid=True)
    pts = lambda e: [(float(t), float(v)) for t, v in zip(T[::100], e[::100])]
    c.curve(pts(ERR["max"]), color="accent", width=style.CURVE)
    for x in REF:
        c.point((float(x), float(math.exp(x) - C[0] - C[1] * x)), r=1.5, color="accent")
    c.curve(pts(ERR["2"]), color="ink", width=style.VECTOR)
    c.curve(pts(ERR["1"]), color="ink", width=style.VECTOR, dash="dashed")
    c.label((1, float(ERR["max"][-1])), r"\infty", pos="right", size="footnotesize", color="accent")
    c.label((1, float(ERR["2"][-1])), r"2", pos="right", size="footnotesize")
    c.label((1, float(ERR["1"][-1])), r"1", pos="right", size="footnotesize")
