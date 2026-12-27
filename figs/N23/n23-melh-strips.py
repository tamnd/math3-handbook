"""N23, Chapter 11, fig:melh-strips. The fundamental strips of six functions as intervals of Re s.

The program compares the ends with the slopes of ln|f| against ln x near 0 and near infinity: the left end is minus the slope
at 0, and the right end minus the slope at infinity.
"""

import math

from mhb.figlib import FULL, figure

INF = math.inf
ROWS = (
    ("e^{-x}", 0, INF, lambda x: math.exp(-x)),
    (r"\tfrac{1}{e^x - 1}", 1, INF, lambda x: 1 / math.expm1(x)),
    (r"\tfrac{1}{1 + x}", 0, 1, lambda x: 1 / (1 + x)),
    (r"\tfrac{1}{1 + x^2}", 0, 2, lambda x: 1 / (1 + x * x)),
    (r"\ln(1 + x)", -1, 0, lambda x: math.log1p(x)),
    ("x^2 e^{-x}", -2, INF, lambda x: x * x * math.exp(-x)),
)


def slope(f, x, q):
    return math.log(f(x * q) / f(x)) / math.log(q)


for _name, _a, _b, _f in ROWS:
    assert abs(-slope(_f, 1e-7, 1.5) - _a) < 1e-3
    if _b == INF:
        assert -slope(_f, 300.0, 1.5) > 100
    else:
        assert abs(-slope(_f, 1e40, 1e10) - _b) < 0.02

ALT = ("Six rows above a number line for the real part of s from minus 2 to 4. Each row has a function and an interval. The "
       "exponential function of minus x: from 0 to the right without end. One over e to the x minus 1: from 1 to the right "
       "without end. One over 1 plus x: from 0 to 1. One over 1 plus x squared: from 0 to 2. The logarithm of 1 plus x: from "
       "minus 1 to 0. The function x squared times e to the minus x: from minus 2 to the right without end.")


@figure("n23-melh-strips", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def strips(c):
    n = len(ROWS)
    c.view(-4.4, 4.6, -0.75, n + 0.1)
    for k in range(-2, 5):
        c.segment((k, 0), (k, n), color="light", width=0.5)
        c.label((k, 0), str(k), pos="below", size="footnotesize", gap=4)
    c.arrow((-2.5, 0), (4.5, 0), color="muted", width=0.7)
    c.label((4.5, 0), r"\operatorname{Re} s", pos="below left", size="footnotesize", gap=4)
    for i, (name, a, b, f) in enumerate(ROWS):
        y = n - 0.5 - i
        c.label((-4.3, y), name, pos="right", size="footnotesize", gap=0)
        if b == INF:
            c.arrow((a, y), (4.4, y), color="series1", width=1.8)
        else:
            c.segment((a, y), (b, y), color="series1", width=1.8)
            c.point((b, y), color="series1", hollow=True, r=2.2)
        c.point((a, y), color="series1", hollow=True, r=2.2)
