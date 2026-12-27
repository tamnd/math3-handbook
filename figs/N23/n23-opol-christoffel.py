"""N23, Chapter 8, fig:opol-christoffel. The Christoffel functions of the Legendre weight, times n, and their limit.

lambda_n(x) = 1/(p_0(x)^2 + ... + p_{n-1}(x)^2) with p_k = sqrt(k + 1/2) P_k. The program checks the value 2/n^2 at the ends
and the values at 0.
"""

import math

from mhb.figlib import FULL, figure


def scaled(n, x):
    a, b, s = 1.0, x, 0.0
    for k in range(n):
        s += (k + 0.5) * a * a
        a, b = b, ((2 * k + 3) * x * b - (k + 1) * a) / (k + 2)
    return n / s


def limit(x):
    return math.pi * math.sqrt(max(0.0, 1 - x * x))


for _n, _v in ((5, 2.8444), (10, 3.3022), (20, 3.2214)):
    assert abs(scaled(_n, 1.0) - 2 / _n) < 1e-12 and abs(scaled(_n, 0.0) - _v) < 1e-3
for _x in (0.0, 0.3, 0.7, 0.9):
    assert abs(scaled(2000, _x) - limit(_x)) < 5e-3

ALT = ("Three wavy curves over the interval from -1 to 1 that follow a dashed half ellipse of the height pi. The curve for n = 5 has "
       "large waves, the curve for n = 10 has smaller ones, and the curve for n = 20 is close to the half ellipse. At the "
       "ends the curves have small positive values.")


@figure("n23-opol-christoffel", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def christoffel(c):
    c.axes(-1, 1, 0, 3.5, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1, 2], over=0.1, zero="0")
    c.label((0, math.pi), r"\pi", pos="above left", size="footnotesize", gap=8)
    pts = [(math.cos(math.pi * k / 200), limit(math.cos(math.pi * k / 200))) for k in range(201)]
    c.curve(pts, color="ink", width=0.9, dash="dashed")
    for n, col, x, at in ((5, "series1", 0.28, (0.34, 3.5)), (10, "series2", 0.57, (0.68, 3.1)), (20, "series3", -0.7, (-0.8, 2.9))):
        c.curve([(math.cos(math.pi * k / 400), scaled(n, math.cos(math.pi * k / 400))) for k in range(401)], color=col, width=1.2)
        c.segment((x, scaled(n, x)), at, color=col, width=0.5)
        c.label(at, f"n = {n}", pos="above", size="scriptsize", color=col, gap=2)
