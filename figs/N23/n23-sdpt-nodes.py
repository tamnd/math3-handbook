"""N23, Chapter 6, fig:sdpt-nodes. The path for Ai(x), its nodes, and the error of the trapezoidal rule.

The path is t = sqrt(x) (cosh(theta) + i sqrt(3) sinh(theta)). The program compares the rule with the values of Ai(1) and Ai(5) in
20 digits, and checks the first two rows of the table in Section 6.9.
"""

import math

from mhb.figlib import FULL, figure

AI = {1: 0.13529241631288141552, 5: 1.0834442813607441735e-4}


def rule(x, h, n):
    z = 2 / 3 * x**1.5
    s = math.exp(-z) / 2 + sum(math.exp(-z * math.cosh(3 * k * h)) * math.cosh(k * h) for k in range(1, n))
    return math.sqrt(3 * x) / math.pi * h * s


def err(x, h):
    n = int(math.acosh(1 + 45 / (2 / 3 * x**1.5)) / 3 / h) + 2
    return abs(rule(x, h, n) / AI[x] - 1)


for _x, _n, _h, _e in ((1, 5, 0.25, 4.6e-6), (1, 10, 0.15, 9.7e-10), (5, 5, 0.15, 3.6e-7), (5, 10, 0.1, 2.2e-11)):
    assert abs(abs(rule(_x, _h, _n) / AI[_x] - 1) / _e - 1) < 0.02

X = 5


def path(th):
    return (math.sqrt(X) * math.cosh(th), math.sqrt(3 * X) * math.sinh(th))


assert all(abs(((complex(*path(k / 10))) ** 3 / 3 - X * complex(*path(k / 10))).imag) < 1e-9 for k in range(-9, 10))
FIT = [(m / 2, math.log10(err(x, 2 / m))) for x in (1,) for m in range(4, 26) if err(x, 2 / m) > 2e-14]
FIT5 = [(m / 2, math.log10(err(5, 2 / m))) for m in range(4, 26) if err(5, 2 / m) > 2e-14]
assert all(p[1] > q[1] for p, q in zip(FIT, FIT[1:])) and all(p[1] > q[1] for p, q in zip(FIT5, FIT5[1:]))

ALT = ("Left: a curve open to the right that crosses the horizontal axis at a right angle at about 2.24, with 19 dots on it. The "
       "dots are closest near the axis. Right: two rows of dots that fall nearly on straight lines from about "
       "10^-1 at 2 to about 10^-13. The row for Ai(1) falls faster than the row for Ai(5).")


@figure("n23-sdpt-nodes", size=(FULL, 2.6), aspect="auto", alt=ALT, panels=2)
def nodes(left, right):
    left.axes(0, 4.6, -4.6, 4.6, xlabel="", ylabel="", xticks=[1, 2, 3, 4], yticks=[-4, -2, 2, 4], over=0.2, zero="0")
    left.path([path(k / 100) for k in range(-100, 101)], color="series1", width=1.2)
    left.points([path(k / 10) for k in range(-9, 10)], color="ink", r=1.5)
    right.axes(0, 13, -14, 0.4, xlabel=r"\tfrac1h", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[-12, -8, -4, 0],
               yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], over=0.3, zero="", origin=(0, -14))
    for pts, col, name, at in ((FIT, "series2", r"\mathrm{Ai}(1)", 6), (FIT5, "series1", r"\mathrm{Ai}(5)", 8)):
        right.points(pts, color=col, r=1.6)
        right.label(pts[at], name, pos="below left" if col == "series2" else "above right", size="footnotesize", color=col, gap=4)
