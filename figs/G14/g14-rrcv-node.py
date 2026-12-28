"""G14, Chapter 6, fig:rrcv-node. The nodal cubic y^2 = x^2(x + 1), its normalization, and the form dx/y.

The normalization is the t-line with x = t^2 - 1, y = t(t^2 - 1). The form is dx/y = 2 dt/(t^2 - 1).
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure


def x(t):
    return t * t - 1


def y(t):
    return t * (t * t - 1)


for q in (Fraction(3), Fraction(-2, 5)):
    assert y(q) ** 2 == x(q) ** 2 * (x(q) + 1)
    assert Fraction(2) * q / y(q) == Fraction(2) / (q * q - 1)       # dx/y = 2t dt / y
RES = {a: Fraction(2, 2 * a) for a in (1, -1)}                       # the numerator over the derivative 2t
assert RES == {1: 1, -1: -1}
K, S = 1.25, 7.0

ALT = ("Left: a vertical line, the normalization, with two marked points. The upper point has the residue 1 and the lower "
       "point the residue minus 1. An arrow leads to the right, to a curve that crosses itself in the point P. The two "
       "branches at P have the colors of the two points.")


@figure("g14-rrcv-node", size=(FULL, 2.4), alt=ALT)
def node(c):
    for a, b, col in ((-1.45, -0.45, "series2"), (-0.45, 0.45, "muted"), (0.45, 1.45, "series1")):
        t = np.linspace(a, b, 61)
        c.segment((0, K * a), (0, K * b), color=col, width=1.4)
        c.polyline([(S + K * x(u), K * y(u)) for u in t], color=col, width=1.4)
    for a, col, name in ((1, "series1", "Q_1"), (-1, "series2", "Q_2")):
        c.point((0, K * a), color=col, r=2.8)
        c.label((-0.12, K * a), name, pos="left", size="small", color=col)
        c.label((0.12, K * a), rf"\operatorname{{Res}} = {RES[a]}", pos="right", size="small", color=col)
    c.point((S, 0), color="ink", r=2.8)
    c.label((S + 0.2, 0), "P", pos="right", size="small")
    c.arrow((2.7, 0), (4.7, 0), width=0.9)
    c.label((3.7, 0.08), r"\pi", pos="above", size="small")
    c.label((0, -K * 1.5), r"\widetilde{C}", pos="below", size="small")
    c.label((S, -K * 1.65), "C", pos="below", size="small")
