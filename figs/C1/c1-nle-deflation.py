"""C1, Chapter 2, fig:nle-deflation. Forward deflation of the polynomial with the roots 2^-1, ..., 2^-14.

The program builds the coefficients of (x - 2^-1) ... (x - 2^-14) in double precision, finds the roots one at a time
by Newton's method with Horner's method on the deflated polynomial, each run started at 1.01 times the root so that
only deflation decides the result, and divides out each computed root from the leading coefficient down, as the Go
functions PolyRootNewton and Deflate of examples/C1/roots do. It checks the claims of the text: with the small roots
first every relative error is below 1e-14; with the large roots first the errors are 1.4e-12, 3.8e-9, 4.4e-6 and
2.5e-3 for the roots 2^-3 to 2^-6 and every root from 2^-7 on has an error above 0.1. Errors above 1 are drawn at 1,
errors of 0 at 10^-17.
"""

import math

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

N = 14
ROOTS = [2.0 ** -k for k in range(1, N + 1)]


def from_roots(rs):
    a = [1.0]
    for r in rs:
        b = [0.0] * (len(a) + 1)
        for i, ai in enumerate(a):
            b[i + 1] += ai
            b[i] -= r * ai
        a = b
    return a


def newton(a, x):
    for _ in range(100):
        p, dp = a[-1], 0.0
        for c in reversed(a[:-1]):
            dp = dp * x + p
            p = p * x + c
        if dp == 0:
            return x
        dx = p / dp
        x -= dx
        if abs(dx) <= 1e-15 * abs(x):
            break
    return x


def deflate(a, r):
    n = len(a) - 1
    q = [0.0] * n
    q[n - 1] = a[n]
    for i in range(n - 2, -1, -1):
        q[i] = r * q[i + 1] + a[i + 1]
    return q


def errors(small_first):
    a, err = from_roots(ROOTS), {}
    for k in (range(N, 0, -1) if small_first else range(1, N + 1)):
        r = newton(a, 1.01 * 2.0 ** -k)
        err[k] = abs(r - 2.0 ** -k) / 2.0 ** -k
        a = deflate(a, r)
    return err


SMALL, LARGE = errors(True), errors(False)
assert max(SMALL.values()) < 1e-14
assert [f"{LARGE[k]:.1e}" for k in (3, 4, 5, 6)] == ["1.4e-12", "3.8e-09", "4.4e-06", "2.5e-03"]
assert all(LARGE[k] > 0.1 for k in range(7, N + 1))


def lg(e):
    return math.log10(min(max(e, 1e-17), 1.0))


ALT = ("A plot of the relative error of the computed root 2^-k against k from 1 to 14, on a scale of powers of ten "
       "from 10^-17 to 1. With the small roots found first (solid) every error stays near 10^-15. With the large "
       "roots found first (dashed) the error climbs by about three powers of ten per root, from 10^-12 at k = 3 to "
       "10^-3 at k = 6, and sits at the top of the plot from k = 7 on.")


@figure("c1-nle-deflation", size=(FULL, 2.2), aspect="auto", alt=ALT)
def deflation(c):
    logaxes(c, 0.5, 14.5, -17, 0.5, xlabel="k", ylabel=r"\text{relative error}", xticks=range(1, 15), xlog=False,
            yticks=[-16, -12, -8, -4, 0], over=0.4)
    for err, col, dash in ((SMALL, "series1", "solid"), (LARGE, "series2", "dashed")):
        pts = [(k, lg(err[k])) for k in range(1, N + 1)]
        c.polyline(pts, color=col, width=style.CURVE, dash=dash)
        for p in pts:
            c.point(p, r=1.2, color=col)
    c.label((10, lg(SMALL[10])), r"\text{small roots first}", pos="above", gap=4, size="footnotesize", color="series1")
    c.label((5, lg(LARGE[5])), r"\text{large roots first}", pos="left", size="footnotesize", color="series2")
