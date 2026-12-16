"""N4, Chapter 6, fig:frob-opening. Three modes of a circular drum of radius 1, seen from above.

The modes are J_0(j_01 r), J_1(j_11 r) cos(theta) and J_0(j_02 r). The program finds the zeros j_01 = 2.40483,
j_11 = 3.83171 and j_02 = 5.52008 by bisection on J from alg:frob-bessel, checks the ratio j_01/j_02 = 0.4357 of the
inner nodal circle, the frequency ratios 1.593 and 2.295 of the text, and the signs of the modes on a polar grid:
the regions drawn in the two shades are exactly the regions where the mode is positive or negative.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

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


def zero(n, a, b):
    for _ in range(80):
        c = (a + b) / 2
        if besselj(n, a) * besselj(n, c) <= 0:
            b = c
        else:
            a = c
    return (a + b) / 2


J01, J02, J11 = zero(0, 2.0, 3.0), zero(0, 5.0, 6.0), zero(1, 3.5, 4.2)
assert abs(J01 - 2.40483) < 1e-5 and abs(J02 - 5.52008) < 1e-5 and abs(J11 - 3.83171) < 1e-5
R0 = J01 / J02
assert abs(R0 - 0.4357) < 1e-4
assert abs(J11 / J01 - 1.593) < 1e-3 and abs(J02 / J01 - 2.295) < 1e-3
for r in np.linspace(0.01, 0.99, 50):
    assert besselj(0, J01 * r) > 0 and besselj(1, J11 * r) > 0
    assert (besselj(0, J02 * r) > 0) == (r < R0)

ALT = ("Three discs side by side. The left disc has one shade and only its rim as a nodal line. The middle disc is "
       "split by a vertical diameter into a right half of one shade and a left half of the other shade. The right "
       "disc has an inner disc of one shade, of a bit less than half the radius, and an outer ring of the other "
       "shade, with the inner circle as a second nodal line.")
H_IN = 1.75
TH = np.linspace(0.0, 2 * math.pi, 181)


def disc(r):
    return [(float(r * math.cos(t)), float(r * math.sin(t))) for t in TH]


def half(sign):
    th = np.linspace(-math.pi / 2, math.pi / 2, 91)
    return [(float(sign * math.cos(t)), float(math.sin(t))) for t in th]


def frame(c):
    c.view(-1.25, 1.25, -1.2, 1.2)


@figure("n4-frob-opening", size=(FULL, H_IN), panels=3, aspect="equal", alt=ALT)
def opening(a, b, d):
    frame(a)
    a.region(disc(1.0), color="series1")
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    a.label((0, 0), "+", pos="center", color="ink")
    a.caption = r"mode $(0, 1)$"
    frame(b)
    b.region(half(1), color="series1")
    b.region(half(-1), color="series2")
    b.segment((0, -1), (0, 1), color="ink", width=style.CURVE)
    b.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    b.label((0.5, 0), "+", pos="center", color="ink")
    b.label((-0.5, 0), "-", pos="center", color="ink")
    b.caption = r"mode $(1, 1)$"
    frame(d)
    d.region(disc(1.0), color="series2")
    d.region(disc(R0), color="series1")
    d.circle((0, 0), R0, color="ink", width=style.CURVE)
    d.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    d.label((0, 0), "+", pos="center", color="ink")
    d.label((0, 0.72), "-", pos="center", color="ink")
    d.caption = r"mode $(0, 2)$"
