"""N4, Chapter 6, fig:frob-bessel-asymptotic. J_0 against its large-x form sqrt(2/(pi x)) cos(x - pi/4).

J_0 comes from alg:frob-bessel. The program checks J_0(10) and J_0(20) against values from the series in 60-digit
arithmetic, and computes the largest difference of J_0 and the form on [10, 30] and on [25, 30]. It checks that
this difference times x^(3/2) stays bounded, the size of the O(1/x) term of eq:frob-bessel-asymptotic.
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


assert abs(besselj(0, 10.0) + 0.24593576445134835) < 1e-13
assert abs(besselj(0, 20.0) - 0.16702466434058316) < 1e-13
XS = np.linspace(0.01, 30.0, 3000)
J0 = np.array([besselj(0, float(x)) for x in XS])
FORM = np.sqrt(2 / (math.pi * XS)) * np.cos(XS - math.pi / 4)
D = np.abs(J0 - FORM)
D10 = float(np.max(D[XS >= 10]))
D25 = float(np.max(D[XS >= 25]))
assert 0.002 < D10 < 0.005 and 0.0005 < D25 < 0.0012, (D10, D25)
assert np.max((D * XS ** 1.5)[XS >= 5]) < 0.15

ALT = ("Two panels. Left: over x from 0 to 12, a solid oscillating curve that starts at height 1 and a dashed "
       "curve that starts far above it near 0 and lies on the solid curve from about x = 3 on. Right: the difference "
       "of the two curves over x from 3 to 30, a small oscillation whose amplitude shrinks from about 0.016 to below "
       "0.001.")
H_IN = 2.0
DIFF = J0 - FORM


@figure("n4-frob-bessel-asymptotic", size=(FULL, H_IN), panels=2, aspect="auto", alt=ALT)
def bessel_asymptotic(a, b):
    a.view(-0.6, 13.2, -0.6, 1.3)
    a.axes(0, 12.5, -0.55, 1.2, xlabel="x", ylabel="y", xticks=[4, 8], yticks=[-0.5, 0.5, 1], halo=True)
    sel = XS <= 12.0
    a.path([(float(x), float(y)) for x, y in zip(XS[sel], FORM[sel]) if abs(y) <= 1.2], color="series2",
           width=style.VECTOR, dash="dashed")
    a.path([(float(x), float(y)) for x, y in zip(XS[sel], J0[sel])], color="series1", width=style.CURVE)
    a.label((0.4, 1.0), "J_0", pos="right", color="series1", size="footnotesize", halo=True)
    a.caption = r"$J_0$ and its form"
    b.view(1.0, 32.0, -0.021, 0.021)
    b.axes(3, 30.5, -0.02, 0.02, xlabel="x", ylabel="", xticks=[10, 20], yticks=[-0.01, 0.01], origin=(3.0, 0.0), zero="", halo=True)
    sel = XS >= 3.0
    b.path([(float(x), float(y)) for x, y in zip(XS[sel], DIFF[sel])], color="series1", width=style.VECTOR)
    b.caption = r"the difference"
