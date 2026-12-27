"""N23, Chapter 7, fig:hygf-connection. Four solutions of the hypergeometric equation for a = 1/3, b = 1/4, c = 5/6.

For an argument x > 1/2 the program uses the connection formula, and it compares with the series at x = 0.7. A second check
is the differential equation itself, with difference quotients.
"""

import math

from mhb.figlib import FULL, figure

A, B, C = 1 / 3, 1 / 4, 5 / 6
g = math.gamma


def series(a, b, c, x):
    t, s = 1.0, 0.0
    for n in range(3000):
        s += t
        t *= (a + n) * (b + n) / ((c + n) * (1 + n)) * x
        if t < 1e-17:
            break
    return s


def hyp(a, b, c, x):
    if x <= 0.5:
        return series(a, b, c, x)
    d = c - a - b
    return (g(c) * g(d) / (g(c - a) * g(c - b)) * series(a, b, 1 - d, 1 - x)
            + g(c) * g(-d) / (g(a) * g(b)) * (1 - x) ** d * series(c - a, c - b, 1 + d, 1 - x))


def f1(x):
    return hyp(A, B, C, x)


def f2(x):
    return x ** (1 - C) * hyp(A - C + 1, B - C + 1, 2 - C, x)


def g1(x):
    return hyp(A, B, A + B - C + 1, 1 - x)


def g2(x):
    return (1 - x) ** (C - A - B) * hyp(C - A, C - B, C - A - B + 1, 1 - x)


C1 = g(C) * g(C - A - B) / (g(C - A) * g(C - B))
C2 = g(C) * g(A + B - C) / (g(A) * g(B))
assert abs(C1 - 1.5104) < 5e-5 and abs(C2 + 0.5697) < 5e-5
assert abs((A - C + 1) - 0.5) < 1e-15 and abs((B - C + 1) - 5 / 12) < 1e-15 and abs((2 - C) - 7 / 6) < 1e-15
for _x in (0.55, 0.7, 0.85):
    assert abs(f1(_x) - series(A, B, C, _x)) < 1e-12
for _x in (0.1, 0.3, 0.6, 0.9):
    assert abs(f1(_x) - C1 * g1(_x) - C2 * g2(_x)) < 1e-12
    for _w in (f1, f2, g1, g2):
        _h = 1e-4
        _d1, _d2 = (_w(_x + _h) - _w(_x - _h)) / (2 * _h), (_w(_x + _h) - 2 * _w(_x) + _w(_x - _h)) / _h ** 2
        assert abs(_x * (1 - _x) * _d2 + (C - (A + B + 1) * _x) * _d1 - A * B * _w(_x)) < 1e-4

ALT = ("Two panels over the interval from 0 to 1. The same thick curve is in both. It starts at 1 and goes up to 1.51. "
       "Left: a thinner curve starts at 0 with a vertical tangent and ends near 2.03. Right: one thinner curve goes down "
       "from 1.81 to 1. Another one goes down from 3.04 to 0, with a vertical tangent at 1.")


@figure("n23-hygf-connection", size=(FULL, 2.5), aspect="auto", alt=ALT, panels=2)
def connection(left, right):
    xs = [math.sin(math.pi * j / 400) ** 8 / (math.sin(math.pi * j / 400) ** 8 + math.cos(math.pi * j / 400) ** 8)
          for j in range(1, 200)]
    ends = {f1: (1.0, C1), f2: (0.0, g(7 / 6) * g(1 / 4) / (g(2 / 3) * g(3 / 4))),
            g1: (g(3 / 4) * g(1 / 6) / (g(5 / 12) * g(1 / 2)), 1.0), g2: (g(5 / 4) * g(1 / 6) / (g(3 / 4) * g(2 / 3)), 0.0)}

    def draw(c, f, col, w):
        c.curve([(0, ends[f][0])] + [(x, f(x)) for x in xs] + [(1, ends[f][1])], color=col, width=w)

    for c in (left, right):
        c.axes(0, 1, 0, 3.1, xlabel="z", ylabel="", xticks=[0, 0.5, 1], yticks=[0, 1, 2, 3], over=0.08, zero="")
        c.segment((1, 0), (1, 3.1), color="muted", width=0.5, dash="dashed")
    draw(left, f2, "series2", 1.2)
    draw(left, f1, "series1", 1.9)
    draw(right, g1, "series3", 1.2)
    draw(right, g2, "series4", 1.2)
    draw(right, f1, "series1", 1.9)
    left.label((0.62, f1(0.62)), "F", pos="below", size="small", color="series1", gap=5)
    left.label((0.62, f2(0.62)), r"z^{1/6} F(\frac12, \frac{5}{12}; \frac76; z)", pos="above", size="scriptsize",
               color="series2", gap=6)
    right.label((0.12, f1(0.12)), "F", pos="below", size="small", color="series1", gap=4)
    right.label((0.88, g1(0.88)), "G_1", pos="below", size="small", color="series3", gap=3)
    right.label((0.35, g2(0.35)), "G_2", pos="above right", size="small", color="series4", gap=2)
