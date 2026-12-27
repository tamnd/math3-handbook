"""N23, Chapter 11, fig:melh-eigen. The functions exp(-x^2/2) L_n(x^2) for n = 0, 1, 2, 3.

The program checks with the rule of Simpson that the Hankel transform of order 0 multiplies them by (-1)^n, and counts
the zeros.
"""

import math

from mhb.figlib import FULL, figure


def laguerre(n, t):
    a, b = 1.0, 1.0 - t
    if n == 0:
        return a
    for k in range(1, n):
        a, b = b, ((2 * k + 1 - t) * b - k * a) / (k + 1)
    return b


def phi(n, x):
    return math.exp(-x * x / 2) * laguerre(n, x * x)


def j0(x):
    m = 60
    return math.fsum(math.cos(x * math.sin(math.pi * (k + 0.5) / m)) for k in range(m)) / m


def hankel(n, y, top=11.0, m=1100):
    h = top / m
    v = [phi(n, k * h) * j0(k * h * y) * k * h for k in range(m + 1)]
    return h / 3 * (v[0] + v[-1] + 4 * math.fsum(v[1:-1:2]) + 2 * math.fsum(v[2:-1:2]))


GRID = [0.003 + 0.01 * _k for _k in range(500)]
for _n in range(4):
    assert phi(_n, 0) == 1
    assert all(abs(hankel(_n, _y) - (-1) ** _n * phi(_n, _y)) < 1e-8 for _y in (0.3, 1.1, 2.4))
    assert sum(phi(_n, _a) * phi(_n, _b) < 0 for _a, _b in zip(GRID, GRID[1:])) == _n

ALT = ("Four curves for x from 0 to 5 that all start at 1. The curve 0 is a bell that falls to 0 without a sign change. The curve "
       "1 is dashed and crosses the axis at 1, with a low point near minus 0.45. The curve 2 is solid and crosses two times. "
       "The curve 3 is dashed and crosses three times. All are close to 0 at x = 5.")


@figure("n23-melh-eigen", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def eigen(c):
    c.axes(0, 5.25, -0.65, 1.1, xlabel="", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[-0.5, 0.5, 1],
           over=0.12, halo=[f"x{k}" for k in range(1, 6)])
    c.label((5.37, 0), "x", pos="below", size="small", gap=4)
    spots = ((0.85, "above right"), (1.55, "below"), (2.9, "above right"), (3.15, "below right"))
    for n, (x, pos) in enumerate(spots):
        c.function(lambda t, n=n: phi(n, t), 0, 5, n=300, color=f"series{n + 1}", width=1.3,
                   dash="dashed" if n % 2 else "solid")
        c.label((x, phi(n, x)), rf"\phi_{n}", pos=pos, size="small", color=f"series{n + 1}", gap=3)
