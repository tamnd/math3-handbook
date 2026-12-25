"""N20, Chapter 12, fig:scon-foliation. Scaled copies of the curve of one minimal hypersurface in R^8 on both sides of the cone.

The curve solves theta' = 3 (cos theta / v - sin theta / u) from (1, 0) at a right angle. The program checks that the quotient v/u grows
along the curve and stays below 1. So a ray from the origin meets the curve once, and scaled copies do not cross.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

K, TOP = 3, 2.0


def f(y):
    return np.array([math.cos(y[2]), math.sin(y[2]), K * (math.cos(y[2]) / y[1] - math.sin(y[2]) / y[0])])


def profile(limit, h=2e-3):
    e = h / 10
    y, s, out = np.array([1 + K * e * e / (2 * K + 2), e, math.pi / 2 - K * e / (K + 1)]), e, [np.array([1.0, 0, math.pi / 2])]
    while y[0] < limit:
        out.append(y)
        d = h * max(min(1, 20 * y[1]), min(s, 3))
        a = f(y)
        b = f(y + d / 2 * a)
        c = f(y + d / 2 * b)
        y, s = y + d / 6 * (a + 2 * b + 2 * c + f(y + d * c)), s + d
    return np.array(out)


C = profile(40)
q = C[:, 1] / C[:, 0]
assert (np.diff(q) > 0).all() and q[-1] < 1 and q[-1] > 0.999
ALT = ("A quarter plane with the diagonal from the origin. Below it six curves start on the horizontal axis at a right angle and bend "
       "toward the diagonal without meeting it or each other. Six mirror images start on the vertical axis above the diagonal.")


@figure("n20-scon-foliation", size=(FULL * 0.75, 3.4), alt=ALT)
def draw(a):
    a.axes(0, TOP, 0, TOP, xlabel="u", ylabel="v", xticks=(1,), yticks=(1,), over=0.14)
    a.segment((0, 0), (TOP, TOP), color="ink", width=1.4)
    for lam in (0.2, 0.45, 0.7, 1.0, 1.3, 1.6):
        p = C[:, :2] * lam
        p = p[p[:, 0] <= TOP]
        p = np.vstack([p[::max(1, len(p) // 90)], p[-1:]])
        a.path(p, color="series1", width=1.6 if lam == 1.0 else 0.9)
        a.path(p[:, ::-1], color="series2", width=1.6 if lam == 1.0 else 0.9)
