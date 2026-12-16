"""N4, Chapter 6, fig:frob-bessel-y. The Bessel functions of the second kind Y_0 and Y_1 on (0, 20].

Y_0 is the series of eq:frob-y0 with J_0 from alg:frob-bessel, and Y_1 = -Y_0' is its derivative term by term. The
program checks Y_0(1), Y_1(1), Y_0(10), Y_1(10) against tabulated values to 1e-9, the Wronskian
J_1 Y_0 - J_0 Y_1 = 2/(pi x) on the grid to 1e-9, and Y_1 = -Y_0' by central differences.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

def besselj(n, x):
    """J_n(x) by the series for small x and the normalized downward recurrence otherwise (alg:frob-bessel)."""
    if x == 0:
        return 1.0 if n == 0 else 0.0
    if x * x < 4 * (n + 1):
        h, t = x / 2, 1.0
        for k in range(1, n + 1):
            t *= h / k
        s = t
        for m in range(1, 200):
            t *= -h * h / (m * (m + n))
            s += t
            if abs(t) < 1e-17 * abs(s):
                break
        return s
    big = max(n, x)
    m = int(big) + 20 + int(math.sqrt(40 * big))
    m += m % 2
    nxt, cur, norm, jn = 0.0, 1e-300, 0.0, 0.0
    for k in range(m, 0, -1):
        nxt, cur = cur, 2 * k / x * cur - nxt
        if k - 1 == n:
            jn = cur
        if (k - 1) % 2 == 0 and k - 1 > 0:
            norm += 2 * cur
        if abs(cur) > 1e250:
            nxt, cur, norm, jn = nxt * 1e-250, cur * 1e-250, norm * 1e-250, jn * 1e-250
    return jn / (norm + cur)


GAMMA = 0.5772156649015329


def y0y1(x):
    """Y_0(x) and Y_1(x) from the series eq:frob-y0 and its derivative."""
    h = x / 2
    s, ds, hm, t = 0.0, 0.0, 0.0, 1.0
    for m in range(1, 120):
        hm += 1 / m
        t *= h * h / (m * m)
        s += (-1) ** (m + 1) * hm * t
        ds += (-1) ** (m + 1) * hm * t * 2 * m / x
        if t < 1e-18:
            break
    j0, j1 = besselj(0, x), besselj(1, x)
    lg = math.log(h) + GAMMA
    y0 = 2 / math.pi * (lg * j0 + s)
    y1 = -2 / math.pi * (j0 / x - lg * j1 + ds)
    return y0, y1


for x, a, b in ((1.0, 0.08825696421567696, -0.7812128213002887), (10.0, 0.055671167283599395, 0.24901542420695388)):
    y0, y1 = y0y1(x)
    assert abs(y0 - a) < 1e-9 and abs(y1 - b) < 1e-9, (x, y0, y1)
XS = np.linspace(0.02, 20.0, 1600)
Y = np.array([y0y1(float(x)) for x in XS])
for x, (y0, y1) in zip(XS, Y):
    w = besselj(1, float(x)) * y0 - besselj(0, float(x)) * y1
    assert abs(w - 2 / (math.pi * x)) < 1e-9 * max(1.0, 1 / x)
for x in (0.5, 3.0, 12.0):
    d = (y0y1(x + 1e-5)[0] - y0y1(x - 1e-5)[0]) / 2e-5
    assert abs(d + y0y1(x)[1]) < 1e-7

ALT = ("Two curves over x from 0 to 20. The solid curve comes up from minus infinity near 0 like a logarithm, and "
       "the dashed curve comes up faster, like minus one over x. Both then oscillate with decreasing amplitude, "
       "the dashed curve a quarter period behind the solid one.")
H_IN = 2.2
LO = -1.15


def clip(col):
    return [(float(x), float(y)) for x, y in zip(XS, Y[:, col]) if y >= LO]


@figure("n4-frob-bessel-y", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def bessel_y(c):
    c.view(-0.8, 21.5, -1.25, 0.8)
    c.axes(0, 20.5, -1.15, 0.7, xlabel="x", ylabel="y", xticks=[5, 10, 15], yticks=[-1, -0.5, 0.5])
    c.path(clip(1), color="series2", width=style.VECTOR, dash="dashed")
    c.path(clip(0), color="series1", width=style.CURVE)
    c.label((2.2, 0.52), "Y_0", pos="above", color="series1", size="footnotesize")
    c.label((0.95, -1.0), "Y_1", pos="right", color="series2", size="footnotesize")
