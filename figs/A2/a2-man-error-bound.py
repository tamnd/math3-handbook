"""A2, Chapter 13, fig:man-error-bound. Elimination leaves a small residual, and the error follows kappa times u.

For 41 matrices of order 12 with kappa_2 = 10^0, 10^0.3, ..., 10^12 (A = U^T diag(sigma) V with random orthonormal
U and V and sigma_i from 1 down to 1/kappa in geometric steps), the program solves A y = b, b = A x, by Gaussian
elimination with partial pivoting in float64, all in Python floats so that the numbers are the same on every
machine. It plots log10 of the relative error |y - x| / |x| (dots) and of the relative residual |b - A y| / |b|
(circles) against log10 kappa, with the line u kappa, u = 2^-53. The residual stays near u for every kappa. The
error grows like u kappa and stays below 10 u kappa, and it obeys the bound kappa |r| / |b| of Section 13.3.
"""

import math
import random

from mhb.figlib import FULL, figure, style

U = 2.0 ** -53
N = 12


def orthonormal(rng, n):
    rows = []
    while len(rows) < n:
        v = [rng.gauss(0, 1) for _ in range(n)]
        for _ in range(2):
            for w in rows:
                d = sum(p * q for p, q in zip(v, w, strict=True))
                v = [p - d * q for p, q in zip(v, w, strict=True)]
        s = math.sqrt(sum(p * p for p in v))
        rows.append([p / s for p in v])
    return rows


def solve(a, b):
    n = len(a)
    u, c = [r[:] for r in a], b[:]
    for k in range(n - 1):
        p = max(range(k, n), key=lambda i: abs(u[i][k]))
        u[k], u[p], c[k], c[p] = u[p], u[k], c[p], c[k]
        for i in range(k + 1, n):
            f = u[i][k] / u[k][k]
            for j in range(k + 1, n):
                u[i][j] -= f * u[k][j]
            c[i] -= f * c[k]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (c[i] - sum(u[i][j] * x[j] for j in range(i + 1, n))) / u[i][i]
    return x


def norm(v):
    return math.sqrt(sum(t * t for t in v))


RNG = random.Random(2026)
DATA = []                                     # (log10 kappa, log10 error, log10 residual)
for step in range(41):
    lk = 0.3 * step
    sig = [10 ** (-lk * i / (N - 1)) for i in range(N)]
    uu, vv = orthonormal(RNG, N), orthonormal(RNG, N)
    a = [[sum(uu[k][i] * sig[k] * vv[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
    x = [RNG.gauss(0, 1) for _ in range(N)]
    b = [sum(a[i][j] * x[j] for j in range(N)) for i in range(N)]
    y = solve(a, b)
    err = norm([p - q for p, q in zip(y, x, strict=True)]) / norm(x)
    res = norm([b[i] - sum(a[i][j] * y[j] for j in range(N)) for i in range(N)]) / norm(b)
    DATA.append((lk, math.log10(err), math.log10(res)))
LU = math.log10(U)
assert all(e <= lk + LU + 1.0 for lk, e, _ in DATA)            # below 10 u kappa
assert all(r <= LU + 1.0 for _, _, r in DATA)                   # the residual stays near u
assert all(e <= lk + r + 0.1 for lk, e, r in DATA)              # error <= kappa |r| / |b|
assert DATA[-1][1] > -7 and DATA[0][1] < -15

ALT = ("A plot with log10 of kappa from 0 to 12 across and powers of ten from 10^-17 to 10^-4 up. A straight line "
       "rises with slope 1 from 10^-16 at the left to 10^-4 at the right and is marked u kappa. Filled dots, the "
       "errors, lie a little below this line and rise with it. Hollow circles, the residuals, stay in a flat band near "
       "10^-16 across the whole plot.")


@figure("a2-man-error-bound", size=(FULL, 2.5), aspect="auto", alt=ALT)
def error_bound(c):
    c.axes(0, 12.5, -17.5, -3.5, xlabel=r"\log_{10} \kappa_2(A)", ylabel="", xticks=[0, 3, 6, 9, 12],
           yticks=[-16, -12, -8, -4], yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}"],
           origin=(0, -17.5), zero="", grid=True, over=0.3)
    c.segment((0, LU), (12.5, LU + 12.5), color="muted", width=style.VECTOR, dash="dashed")
    c.label((12.5, LU + 12.5), r"u\,\kappa", pos="right", size="footnotesize")
    for lk, e, r in DATA:
        c.point((lk, e), color="accent", r=1.6)
        c.point((lk, r), color="ink", hollow=True, r=1.5)
    c.text((8.2, -12.0), "error", pos="below", size="footnotesize", color="accent")
    c.text((4.5, -14.7), "residual", pos="above", size="footnotesize")
