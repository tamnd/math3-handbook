"""N1, Chapter 9, fig:tay-remainder-band. The sine inside the band of the error bound of T_3.

The band between T_3(x) - |x|^5/120 and T_3(x) + |x|^5/120 on [-2.5, 2.5] is shaded, T_3(x) = x - x^3/6 is
dashed, and the graph of sin is in ink. The program checks that the graph lies in the band.
"""

from math import sin

from mhb.figlib import WIDE, figure, style

X0, X1, N = -2.5, 2.5, 200


def t3(x):
    return x - x**3 / 6


def width(x):
    return abs(x) ** 5 / 120


xs = [X0 + (X1 - X0) * i / N for i in range(N + 1)]
assert all(abs(sin(x) - t3(x)) <= width(x) + 1e-15 for x in xs)
assert abs(width(1) - 1 / 120) < 1e-15 and width(2.5) < 0.82


@figure("n1-remainder-band", size=(WIDE, 2.4), aspect="auto", alt="A shaded band that is very thin around the origin and widens toward both ends; a sine curve runs inside it, and a dashed cubic runs along the middle of the band.")
def band(a):
    a.axes(-2.8, 2.8, -1.6, 1.6, xticks=[-2, -1, 1, 2], yticks=[-1, 1], zero="")
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    upper = [(x, t3(x) + width(x)) for x in xs]
    lower = [(x, t3(x) - width(x)) for x in reversed(xs)]
    a.region(upper + lower, color="accent")
    a.curve(upper, color="accent", width=style.CONSTR)
    a.curve(lower, color="accent", width=style.CONSTR)
    a.function(t3, X0, X1, color="accent", width=style.VECTOR, dash="dashed")
    a.function(sin, X0, X1, color="ink", width=style.CURVE)
    a.label((X1, t3(X1)), "T_3", pos="below right", size="footnotesize", color="accent")
    a.label((X1, sin(X1)), r"\sin", pos="right", size="footnotesize")
