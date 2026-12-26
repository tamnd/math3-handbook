"""N23, Chapter 1, fig:gmfn-digamma. The digamma function on (-4, 4).

The program computes psi(x) with the recursion psi(x) = psi(x + 1) - 1/x, up to an argument above 20, and there with the
first terms of the asymptotic series. It checks psi(1) = -0.5772156649, the zero x0 = 1.4616 with a bisection, the sign on
the two sides of x0, and that psi(x) + 1/(x + n) is bounded next to each pole -n.
"""

import math

from mhb.figlib import FULL, figure

EULER = 0.5772156649015329


def psi(x):
    s = 0.0
    while x < 20:
        s -= 1 / x
        x += 1
    y = 1 / (x * x)
    return s + math.log(x) - 0.5 / x - y * (1 / 12 - y * (1 / 120 - y / 252))


assert abs(psi(1) + EULER) < 1e-10 and abs(psi(2) - 1 + EULER) < 1e-10
assert abs(psi(0.5) + EULER + 2 * math.log(2)) < 1e-10


def cut(p, q, y):
    """The point of (p, q) where the increasing function psi has the value y."""
    for _ in range(60):
        m = (p + q) / 2
        p, q = (m, q) if psi(m) < y else (p, m)
    return (p + q) / 2


X0 = cut(1.0, 2.0, 0.0)
assert abs(X0 - 1.4616) < 5e-5 and psi(1.46) < 0 < psi(1.47)
for _n in range(4):
    for _e in (1e-4, -1e-4):
        assert abs(psi(-_n + _e) + 1 / _e) < 2

ALT = ("The graph of the digamma function between -4 and 4. Dashed vertical lines are at 0, -1, -2 and -3 and at the two "
       "ends. Between two neighboring lines on the left the curve rises from below to above without a bound. For "
       "positive x the curve rises from below at 0, goes through a square at x = 1 below the axis, crosses the height 0 "
       "at a dot near 1.46 and then rises slowly.")
TOP = 6.0


@figure("n23-gmfn-digamma", size=(FULL * 0.72, 2.7), aspect="auto", alt=ALT)
def digamma(c):
    c.axes(-4.4, 4.2, -TOP, TOP, ylabel=r"\psi(x)", xticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4], yticks=[-4, -2, 0, 2, 4],
           over=0.25, zero="", origin=(-4.4, -TOP))
    c.segment((-4.4, 0), (4.2, 0), color="muted", width=0.5)
    for a in (-4, -3, -2, -1, 0, 4):
        c.segment((a, -TOP), (a, TOP), color="muted", width=0.6, dash="dashed")
    for a in (-4, -3, -2, -1):
        c.function(psi, cut(a, a + 0.5, -TOP), cut(a + 0.5, a + 1, TOP), n=200, color="series1", width=1.2)
    c.function(psi, cut(0, 0.5, -TOP), 4, n=300, color="series1", width=1.2)
    c.point((X0, 0), color="ink", r=2.0)
    c.label((X0, 0), "x_0", pos="below right", size="scriptsize", gap=3)
    c.label((1, -EULER), r"\rule{3.6pt}{3.6pt}", pos="center", color="series2")
    c.label((1, -EULER), r"(1, -\gamma)", pos="below right", size="scriptsize", color="series2", gap=6)
