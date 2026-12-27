"""N23, Chapter 8, fig:opol-heine. P_n(cos(z/n)) for n = 5, 10 and 40, and the limit J_0(z).

The program checks the values at z = 2 and that the largest difference from J_0 falls with n.
"""

import math

from mhb.figlib import FULL, figure


def legendre(n, x):
    a, b = 1.0, x
    for k in range(1, n):
        a, b = b, ((2 * k + 1) * x * b - k * a) / (k + 1)
    return b


def f(n, z):
    return legendre(n, math.cos(z / n))


def j0(z):
    return sum(math.cos(z * math.sin(math.pi * (k + 0.5) / 60)) for k in range(60)) / 60


assert abs(j0(2) - 0.2238907791) < 1e-9 and abs(j0(2.404825557695773)) < 1e-9
assert abs(f(10, 2) - 0.166711) < 1e-6 and abs(f(40, 2) - 0.209508) < 1e-6
_d = [max(abs(f(n, k / 20) - j0(k / 20)) for k in range(201)) for n in (5, 10, 40)]
assert _d[0] > _d[1] > _d[2] and _d[2] < 0.05

ALT = ("Four waves that start with the value 1 at 0 and go down to a first minimum of about -0.4 near 3 to 4. The curve for n = 5 has its "
       "zeros farthest to the left. The curve for n = 10 is closer to the dashed limit curve, and the curve for n = 40 "
       "is almost on it.")


@figure("n23-opol-heine", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def heine(c):
    c.axes(0, 10, -0.5, 1, xlabel="", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[-0.4, 0.4, 1], over=0.1, zero="", bare="x8")
    c.label((10.1, 0), "z", pos="right", gap=2)
    for n, col in ((5, "series1"), (10, "series2"), (40, "series3")):
        c.function(lambda z, n=n: f(n, z), 0, 10, n=250, color=col, width=1.2)
    c.function(j0, 0, 10, n=250, color="ink", width=1.0, dash="dashed")
    for n, col, z, at in ((5, "series1", 5.6, (5.2, 0.62)), (10, "series2", 6.4, (6.5, 0.62)), (40, "series3", 7.25, (7.8, 0.62))):
        c.segment((z, f(n, z)), at, color=col, width=0.5)
        c.label(at, f"n = {n}", pos="above", size="scriptsize", color=col, gap=2)
    c.label((1.6, j0(1.6)), "J_0", pos="above right", size="footnotesize", gap=3)
