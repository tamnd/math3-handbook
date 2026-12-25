"""N13, Chapter 2, fig:hip-strip. The strip of Stein's theorem and the factor exp(k (z - t)^2).

At z = x + iy the factor has the modulus exp(k (x - t)^2 - k y^2). The picture uses t = 0.4 and k = 1/2 and shades the
strip by exp(-k y^2), the factor that depends on y. The program checks the modulus, the value 1 at t, and that the
variation in x is at most the factor exp(k).
"""

import cmath
import math

from mhb.figlib import figure

T, K = 0.4, 0.5


def factor(x, y):
    return abs(cmath.exp(K * (complex(x, y) - T) ** 2))


assert factor(T, 0) == 1
for i in range(11):
    for j in range(-20, 21):
        x, y = i / 10, j / 10
        assert abs(factor(x, y) - math.exp(K * (x - T) ** 2 - K * y * y)) < 1e-12
        assert 1 <= factor(x, y) / math.exp(-K * y * y) <= math.exp(K)

H = 2.2
BANDS = 24

ALT = ("A vertical strip between the lines Re z = 0 and Re z = 1. The shading is darkest near the real axis and "
       "fades upwards and downwards. The point theta on the real axis is marked with the letter theta. The left side "
       "carries the bound M_0 e^(c|y|) and the exponents p_0 to q_0, and the right side M_1 e^(c|y|) and p_1 to q_1.")


@figure("n13-hip-strip", size=(4.4, 2.7), aspect="auto", alt=ALT)
def strip(c):
    for b in range(BANDS, 0, -1):
        y, mid = H * b / BANDS, H * (b - 0.5) / BANDS
        c.region([(0, -y), (1, -y), (1, y), (0, y)], color="accent", k=1 - 0.5 * math.exp(-K * mid**2))
    c.axes(-0.9, 1.9, -H, H, xlabel=r"\operatorname{Re} z", ylabel="", xticks=(), yticks=(), over=0.1)
    c.label((1, 0), "1", pos="below right", size="scriptsize")
    c.segment((0, -H), (0, H), color="ink", width=1.3)
    c.segment((1, -H), (1, H), color="ink", width=1.3)
    c.point((T, 0), label=r"\theta", pos="above right", r=1.7)
    c.label((-0.06, 1.35), r"\lVert T_{iy} \rVert \le M_0 e^{c|y|}", pos="left", size="scriptsize")
    c.label((-0.06, 0.65), r"L^{p_0} \to L^{q_0}", pos="left", size="scriptsize")
    c.label((1.06, 1.35), r"\lVert T_{1+iy} \rVert \le M_1 e^{c|y|}", pos="right", size="scriptsize")
    c.label((1.06, 0.65), r"L^{p_1} \to L^{q_1}", pos="right", size="scriptsize")
