"""P2, Chapter 4, fig:mle-normal-surface (02-mle-estimators.md). Contours of the normal log-likelihood in (mu, sigma).

The data are ten values with mean 11.1 and sum of squares W = 15.54 about the mean. l(mu, sigma) = -n log sigma -
(W + n (xbar - mu)^2) / (2 sigma^2). The maximum is at (11.1, sqrt(W/n) = 1.2466). Each contour l = lmax - c is found
on rays from the maximum by bisection; the program asserts that l falls along each ray, so each ray meets the contour
once, and that the gradient is 0 at the maximum.
"""

import math

from mhb.figlib import FULL, figure, style

DATA = [12.1, 9.8, 11.4, 10.6, 13.0, 8.9, 11.9, 10.2, 12.6, 10.5]
N = len(DATA)
MU = sum(DATA) / N
W = sum((x - MU) ** 2 for x in DATA)
SH = math.sqrt(W / N)
assert abs(MU - 11.1) < 1e-12 and abs(W - 15.54) < 1e-9 and abs(SH - 1.2466) < 1e-4


def ll(m, s):
    return -N * math.log(s) - (W + N * (MU - m) ** 2) / (2 * s * s)


LMAX = ll(MU, SH)
h = 1e-6
assert abs((ll(MU + h, SH) - ll(MU - h, SH)) / (2 * h)) < 1e-6
assert abs((ll(MU, SH + h) - ll(MU, SH - h)) / (2 * h)) < 1e-5
LEVELS = (0.5, 2.0, 4.5)


def contour(c):
    pts = []
    for k in range(181):
        t = 2 * math.pi * k / 180
        dx, dy = math.cos(t), 0.5 * math.sin(t)
        vals = [ll(MU + r * dx, SH + r * dy) for r in [i * 0.02 for i in range(200)] if SH + r * dy > 0.05]
        assert all(u > v for u, v in zip(vals, vals[1:]))   # l falls along the ray
        lo, hi = 0.0, 0.0
        while SH + hi * dy > 0.05 and ll(MU + hi * dx, SH + hi * dy) > LMAX - c:
            hi += 0.1
        for _ in range(60):
            mid = (lo + hi) / 2
            if ll(MU + mid * dx, SH + mid * dy) > LMAX - c:
                lo = mid
            else:
                hi = mid
        pts.append((MU + lo * dx, SH + lo * dy))
    return pts


ALT = ("Three nested closed curves in the plane of mu, from 9.3 to 12.9, and sigma, from 0.5 to 3.2. They are the "
       "contours of the log-likelihood 0.5, 2 and 4.5 below its maximum. They surround the maximum at mu 11.1 and "
       "sigma 1.25, marked by a dot. The curves stretch upward: the likelihood falls slowly for large sigma.")


@figure("p2-mle-normal-surface", size=(FULL, 2.3), aspect="auto", alt=ALT)
def normal_surface(a):
    a.axes(9.3, 12.9, 0.5, 3.2, xlabel=r"\mu", ylabel=r"\sigma", xticks=[10, 11, 12], yticks=[1, 2, 3],
           origin=(9.3, 0.5), over=0.1, zero="")
    for c, col in zip(LEVELS, ("accent", "accent", "accent")):
        a.path(contour(c), color=col, width=style.CURVE if c == 0.5 else style.VECTOR, closed=True, smooth=True)
    a.point((MU, SH), color="ink")
    a.label((MU, SH), r"(\bar x, \hat\sigma)", pos="right", size="scriptsize")
    top = max(contour(4.5), key=lambda p: p[1])
    assert top[1] < 3.1 and min(p[0] for p in contour(4.5)) > 9.3
    a.label(top, r"\ell_{\max} - 4.5", pos="below", size="scriptsize", color="accent")
