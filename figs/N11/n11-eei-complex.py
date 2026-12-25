"""N11, Chapter 8, fig:eei-complex. Eigenvalues of two operators with drift, in the complex plane.

(a) The disc with b = 6 d/dtheta: j_{m,k}^2 +- 6 i m. (b) The square with a drift that turns around (1/4, 1/2), by
central differences with 40 steps. The program asserts that the real eigenvalue has the smallest real part.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def bessel(m, x, n=400):
    """J_m(x) as the mean of cos(m t - x sin t)."""
    return sum(math.cos(m * t - x * math.sin(t)) for t in (math.pi * (i + 0.5) / n for i in range(n))) / n


def zeros(m, top):
    out, x, h = [], m + 0.5 if m else 1.0, 0.1
    a = bessel(m, x)
    while x < top:
        b = bessel(m, x + h)
        if a * b < 0:
            lo, hi = x, x + h
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if bessel(m, mid) * a > 0 else (lo, mid)
            out.append(lo)
        x, a = x + h, b
    return out


DISC = [(j * j, s * 6 * m) for m in range(8) for j in zeros(m, 10.0) for s in ((1, -1) if m else (1,)) if j * j <= 100]
FIRST = min(DISC)
assert abs(FIRST[0] - 5.783) < 1e-3 and FIRST[1] == 0


def square(n=40, beta=60.0):
    h, m = 1 / n, n - 1
    a = np.zeros((m * m, m * m))
    for i in range(m):
        for j in range(m):
            x, y, k = (i + 1) * h, (j + 1) * h, i * m + j
            b1, b2 = beta * (0.5 - y), beta * (x - 0.25)
            a[k, k] = 4 / h ** 2
            for di, dj, b in ((1, 0, b1), (-1, 0, -b1), (0, 1, b2), (0, -1, -b2)):
                if 0 <= i + di < m and 0 <= j + dj < m:
                    a[k, (i + di) * m + j + dj] = -1 / h ** 2 + b / (2 * h)
    return np.linalg.eigvals(a)


ALL = sorted(((z.real, z.imag) for z in square()), key=lambda z: z[0])
PRINCIPAL = ALL[0]
assert abs(PRINCIPAL[0] - 34.95) < 0.02 and abs(PRINCIPAL[1]) < 1e-6 and ALL[1][0] > PRINCIPAL[0] + 1
BOX = [z for z in ALL if z[0] <= 250 and abs(z[1]) <= 200]

ALT = ("(a) Points in the complex plane, symmetric to the real axis, on slanted rows. A dashed vertical line goes "
       "through the leftmost point 5.78 on the real axis. (b) A cloud of points, again symmetric to the real axis. The "
       "leftmost one is 34.95 on the axis, on a dashed vertical line. All others are to the right of the line.")


@figure("n11-eei-complex", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    for c, pts, first, x1, y1, xt, yt in ((one, DISC, FIRST, 100, 45, [40, 80], [-40, -20, 20, 40]),
                                          (two, BOX, PRINCIPAL, 250, 200, [100, 200], [-200, -100, 100, 200])):
        c.axes(0, x1, -y1, y1, xlabel=r"\operatorname{Re} \lambda", ylabel=r"\operatorname{Im} \lambda", xticks=xt,
               yticks=yt, over=x1 * 0.08)
        c.segment((first[0], -y1), (first[0], y1), color="muted", width=0.8, dash="dashed")
        for p in pts:
            if p != first:
                c.point(p, color="ink", r=1.4)
        c.point(first, color="accent", r=2.4)
