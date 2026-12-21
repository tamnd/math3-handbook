"""N4, Chapter 6, fig:frob-bessel-j. The Bessel functions J_0, J_1 and J_2 on [0, 20].

The program computes J_n(x) by the series for small x and by the normalized downward recurrence otherwise, the
method of alg:frob-bessel. It checks J_0(1), J_1(10), J_2(20) against values from the series in 60-digit
arithmetic to 1e-13, the first zeros 2.40483 of J_0 and 3.83171 of J_1, that the positive zeros of J_0 and J_1
alternate, that the distance of consecutive zeros of J_0 is at most pi and tends to pi, and that the curves satisfy
Bessel's equation, divided by x^2, by central differences to 1e-5.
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


assert abs(besselj(0, 1.0) - 0.7651976865579666) < 1e-13
assert abs(besselj(1, 10.0) - 0.04347274616886144) < 1e-13
assert abs(besselj(2, 20.0) + 0.16034135192299814) < 1e-13
XS = np.linspace(0.0, 20.0, 1601)
J = {n: np.array([besselj(n, float(x)) for x in XS]) for n in range(3)}
for n in range(3):
    for x in np.linspace(0.5, 19.5, 40):
        h = 1e-4
        y = [besselj(n, float(x) + d) for d in (-h, 0.0, h)]
        d1, d2 = (y[2] - y[0]) / (2 * h), (y[2] - 2 * y[1] + y[0]) / (h * h)
        assert abs(d2 + d1 / x + (1 - n * n / (x * x)) * y[1]) < 1e-5


def zeros(n):
    out = []
    ys = J[n]
    for k in range(1, len(XS) - 1):
        if ys[k] * ys[k + 1] < 0:
            a, b = float(XS[k]), float(XS[k + 1])
            for _ in range(60):
                c = (a + b) / 2
                if besselj(n, a) * besselj(n, c) <= 0:
                    b = c
                else:
                    a = c
            out.append((a + b) / 2)
    return out


Z0, Z1 = zeros(0), zeros(1)
assert abs(Z0[0] - 2.40483) < 1e-5 and abs(Z1[0] - 3.83171) < 1e-5
ALL = sorted([(z, 0) for z in Z0] + [(z, 1) for z in Z1])
assert all(p[1] != q[1] for p, q in zip(ALL, ALL[1:]))
GAPS = np.diff(Z0)
assert np.all(GAPS <= math.pi + 1e-9) and abs(GAPS[-1] - math.pi) < 0.01

ALT = ("Three curves over x from 0 to 20. The solid curve starts at height 1 and oscillates with decreasing "
       "amplitude. The dashed and dotted curves start at 0, rise to a first maximum later, and then oscillate in the "
       "same way. The zeros of the solid and the dashed curve alternate.")
H_IN = 2.2


@figure("n4-frob-bessel-j", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def bessel_j(c):
    c.view(-0.8, 21.5, -0.55, 1.15)
    c.axes(0, 20.5, -0.5, 1.05, xlabel="x", ylabel="y", xticks=[5, 10, 15], yticks=[-0.5, 0.5, 1], halo=True)
    pts = lambda n: [(float(x), float(y)) for x, y in zip(XS[::4], J[n][::4])]
    c.path(pts(2), color="series3", width=style.VECTOR, dash="dotted")
    c.path(pts(1), color="series2", width=style.VECTOR, dash="dashed")
    c.path(pts(0), color="series1", width=style.CURVE)
    c.label((0.3, 1.0), "J_0", pos="right", color="series1", size="footnotesize")
    c.label((1.84, 0.58), "J_1", pos="above", color="series2", size="footnotesize")
    c.label((3.3, 0.5), "J_2", pos="above right", color="series3", size="footnotesize")
