"""C4, Chapter 6, fig:gdes-opening. Gradient descent with exact line search on the valley f(x, y) = (x^2 + 10 y^2)/2
from (10, 1).

The gradient is (x, 10 y). The exact step along -g is g.g / g.A.g with A = diag(1, 10). From (10, 1) it is 2/11, and
the next point is (9/11)(10, -1). The same holds at every later point, so x_k = (9/11)^k (10, (-1)^k) and
f(x_k) = 55 (81/121)^k. The program runs the method in exact arithmetic with fractions, checks these formulas, checks
that each new gradient is orthogonal to the previous step, and checks that f first drops below 10^-3 at k = 28. It
draws the level curves of f through the first iterates and the zigzag path, with true proportions."""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

KAPPA = 10


def f(p):
    return (p[0] ** 2 + KAPPA * p[1] ** 2) / 2


def step(p):
    g = (p[0], KAPPA * p[1])
    t = (g[0] ** 2 + g[1] ** 2) / (g[0] ** 2 + KAPPA * g[1] ** 2)
    return t, (p[0] - t * g[0], p[1] - t * g[1]), g


PTS = [(Fraction(10), Fraction(1))]
STEPS = []
for k in range(40):
    t, q, g = step(PTS[-1])
    STEPS.append(t)
    PTS.append(q)
assert all(t == Fraction(2, 11) for t in STEPS)
for k, p in enumerate(PTS):
    assert p == (Fraction(9, 11) ** k * 10, Fraction(9, 11) ** k * (-1) ** k)
    assert f(p) == 55 * Fraction(81, 121) ** k
for k in range(1, 10):
    s = (PTS[k][0] - PTS[k - 1][0], PTS[k][1] - PTS[k - 1][1])
    g = step(PTS[k])[2]
    assert s[0] * g[0] + s[1] * g[1] == 0
assert min(k for k, p in enumerate(PTS) if f(p) < Fraction(1, 1000)) == 28

SHOW = 9
FPTS = [(float(x), float(y)) for x, y in PTS[:SHOW + 1]]
N = 240


def ellipse(c):
    a, b = math.sqrt(2 * c), math.sqrt(2 * c / KAPPA)
    return [(a * math.cos(2 * math.pi * i / N), b * math.sin(2 * math.pi * i / N)) for i in range(N)]


ALT = ("A long flat valley: five nested ellipses centred at the origin, about three times as wide as high, drawn with "
       "true proportions. A path starts at the point (10, 1) near the right end of the outer ellipse and zigzags toward "
       "the origin, crossing the valley axis at each step: down to (8.2, -0.82), up to (6.7, 0.67), and so on. Each "
       "iterate lies on the next smaller ellipse. The segments get shorter by the factor 9/11 at each step.")


@figure("c4-gdes-opening", size=(FULL, 1.75), alt=ALT)
def opening(c):
    c.view(-10.8, 10.8, -3.45, 3.45)
    c.segment((-10.7, 0), (10.7, 0), color="muted", width=0.4)
    c.segment((0, -3.4), (0, 3.4), color="muted", width=0.4)
    for p in FPTS[:5]:
        c.polygon(ellipse(f(p)), color="muted", width=0.5)
    c.polyline(FPTS, color="accent", width=1.0)
    for p in FPTS:
        c.point(p, color="accent", r=1.2)
    c.label(FPTS[0], "x_0 = (10, 1)", pos="above left", size="footnotesize", halo=True)
    c.label(FPTS[1], "x_1", pos="below", size="footnotesize", halo=True)
    c.label(FPTS[2], "x_2", pos="above", size="footnotesize", halo=True)
    c.label(FPTS[3], "x_3", pos="below", size="footnotesize", halo=True)
    c.point((0, 0), color="ink", r=1.2)
    c.label((0, 0), "x^*", pos="below left", size="footnotesize", halo=True)
