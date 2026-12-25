"""G13, Chapter 1, fig:lrs-value. A continuous function with three zeros and the set X_f, and the function epsilon on the double point.

The program checks the three zeros, the signs between them, and epsilon != 0 = epsilon^2 for pairs (a, b) = a + b epsilon.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

Z = [F(-3, 2), F(1, 2), F(2)]
f = lambda x: (x - Z[0]) * (x - Z[1]) * (x - Z[2]) * F(1, 4)
g = lambda x: (x + 1.5) * (x - 0.5) * (x - 2) / 4
assert [x for x in (F(k, 4) for k in range(-12, 13)) if f(x) == 0] == Z
assert f(F(-2)) < 0 < f(F(-1, 2)) and f(F(5, 4)) < 0 < f(F(5, 2))
mul = lambda u, v: (u[0] * v[0], u[0] * v[1] + u[1] * v[0])
EPS = (0, 1)
assert EPS != (0, 0) and mul(EPS, EPS) == (0, 0) and mul((2, 3), (F(1, 2), F(-3, 4))) == (1, 0)

ALT = ("Left: the graph of a continuous function f that crosses the line X at three points. At the points p and q dashed segments "
       "show the values f(p) above and f(q) below the line. The line without the three zeros is thick: it is the open set X_f. Right: one point "
       "with a horizontal arrow through it. The value of epsilon at the point is 0, epsilon is not 0, and its square is 0.")

A, B = -2.15, 2.65


@figure("g13-lrs-value", size=(FULL, 2.3), panels=2, ratios=(1.75, 1.0), alt=ALT)
def value(c, d):
    ends = [A] + [float(z) for z in Z] + [B]
    for a, b in zip(ends, ends[1:]):
        c.segment((a, 0), (b, 0), color="accent", width=2.2)
    c.function(g, -2.15, 2.65, color="ink", width=1.0)
    for z in Z:
        c.point((float(z), 0), color="ink", hollow=True, r=2.2)
    for x, name, below in ((-0.5, "p", True), (1.4, "q", False)):
        c.segment((x, 0), (x, g(x)), color="muted", width=0.7, dash="dashed")
        c.point((x, g(x)), color="ink")
        c.label((x, 0), name, pos="below" if below else "above", size="footnotesize", gap=4)
        c.label((x, g(x)), f"f({name})", pos="above" if below else "below", size="footnotesize")
    c.label((B, 0), "X_f", pos="right", color="accent")
    c.label((B, g(B)), "f", pos="right")

    d.arrow((-0.75, 0), (0.75, 0), color="accent", width=1.3)
    d.point((0, 0), r"\ast", pos="above", color="ink", r=2.4)
    d.label((0.75, 0), r"\varepsilon", pos="right", color="accent")
    d.label((0, -0.45), r"\varepsilon(\ast) = 0", pos="center", size="footnotesize")
    d.label((0, -0.85), r"\varepsilon \ne 0, \quad \varepsilon^2 = 0", pos="center", size="footnotesize")
    d.label((0, 0.85), r"k[\varepsilon]", pos="center")
