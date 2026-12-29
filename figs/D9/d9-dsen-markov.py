"""D9, Chapter 3, fig:dsen-markov. The Chebyshev polynomial T_5(x) = 16x^5 - 20x^3 + 5x on [-1, 1] and its tangent at
x = 1. Checked: T_5 follows from the recursion T_{d+1} = 2x T_d - T_{d-1}, T_5(cos t) = cos 5t at many t, the values
at cos(k pi / 5) for k = 0, ..., 5 are alternately 1 and -1, |T_5| <= 1 on a fine grid of [-1, 1], and T_5'(1) = 25."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from math import cos, pi  # noqa: E402

polys = [[1], [0, 1]]           # coefficients from the constant term up
for d in range(1, 5):
    a, b = polys[d], polys[d - 1]
    nxt = [0] + [2 * v for v in a]
    for k, v in enumerate(b):
        nxt[k] -= v
    polys.append(nxt)
T5 = polys[5]
assert T5 == [0, 5, 0, -20, 0, 16]


def t5(x):
    return sum(v * x ** k for k, v in enumerate(T5))


SLOPE = sum(k * v for k, v in enumerate(T5))
assert SLOPE == 25
assert all(abs(t5(cos(t / 50)) - cos(5 * t / 50)) < 1e-12 for t in range(400))
assert all(abs(t5(cos(k * pi / 5)) - (-1) ** k) < 1e-12 for k in range(6))
assert all(abs(t5(-1 + i / 5000)) <= 1 + 1e-12 for i in range(10001))

ALT = ("Axes with x from minus 1 to 1 and y from minus 1 to 1. A shaded band covers the heights from minus 1 to 1. A "
       "curve waves between the edges of the band, touching them six times, at x = 1 and x = minus 1 among them. A "
       "short steep line touches the curve at x = 1.")


@figure("d9-dsen-markov", size=(3.7, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.region([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="accent", k=0.9)
    c.axes(-1.15, 1.15, -1.25, 1.35, xticks=[0.5, 1], yticks=[-1, 1])
    for x, side in ((-1, "above left"), (-0.5, "above right")):
        c.segment((x, -0.03), (x, 0.03), color="ink", width=style.AXIS)
        c.label((x, 0), str(x), pos=side, size="footnotesize")
    c.function(t5, -1, 1, n=400, color="accent", width=style.CURVE)
    c.segment((0.975, 1 - 25 * 0.025), (1.01, 1 + 25 * 0.01), color="ink", width=style.VECTOR)
    c.label((1.0, 1.0), "T_5'(1) = 25", pos="above left", size="footnotesize")
    for k in range(6):
        c.point((cos(k * pi / 5), (-1) ** k), r=1.6)
