"""N9, Chapter 7, fig:psv-general. Level lines of the first eigenfunction of the L-shaped region.

The region is (0, 2)^2 without [1, 2]^2. The five-point matrix with step 1/40 is inverted by conjugate gradients inside
inverse iteration. The program asserts the eigenvalue 9.6525, that the function is positive, and that it falls along
each ray from its maximum, so that each level line is found by bisection on the rays.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 40
H = 1 / N
I, J = np.meshgrid(np.arange(2 * N + 1), np.arange(2 * N + 1), indexing="ij")
INSIDE = (I > 0) & (J > 0) & (I < 2 * N) & (J < 2 * N) & ~((I >= N) & (J >= N))


def apply(u):
    v = np.zeros_like(u)
    v[1:-1, 1:-1] = 4 * u[1:-1, 1:-1] - u[2:, 1:-1] - u[:-2, 1:-1] - u[1:-1, 2:] - u[1:-1, :-2]
    return np.where(INSIDE, v, 0) / H ** 2


def solve(b):
    x, r = np.zeros_like(b), b.copy()
    p, s = r.copy(), (r * r).sum()
    stop = 1e-22 * s
    while s > stop:
        q = apply(p)
        t = s / (p * q).sum()
        x, r = x + t * p, r - t * q
        s, old = (r * r).sum(), s
        p = r + s / old * p
    return x


U = INSIDE.astype(float)
for _ in range(25):
    U = solve(U)
    U /= math.sqrt((U * U).sum())
LAMBDA = (U * apply(U)).sum()
assert f"{LAMBDA:.4f}" == "9.6525"
assert U[INSIDE].min() > 0
U /= U.max()
M = np.unravel_index(U.argmax(), U.shape)
assert M[0] == M[1] and M[0] < N
C = (M[0] * H, M[1] * H)


def value(x, y):
    i, j = min(int(x / H), 2 * N - 1), min(int(y / H), 2 * N - 1)
    s, t = x / H - i, y / H - j
    return (1 - s) * ((1 - t) * U[i, j] + t * U[i, j + 1]) + s * ((1 - t) * U[i + 1, j] + t * U[i + 1, j + 1])


def inside(x, y):
    return 0 < x < 2 and 0 < y < 2 and not (x >= 1 and y >= 1)


def ray(a):
    """The length of the ray from C in the direction a inside the region."""
    r, step = 0.0, 0.5
    while step > 1e-7:
        if inside(C[0] + (r + step) * math.cos(a), C[1] + (r + step) * math.sin(a)):
            r += step
        else:
            step /= 2
    return r


RAYS = [(2 * math.pi * k / 360, ray(2 * math.pi * k / 360)) for k in range(360)]


def level(z):
    pts = []
    for a, end in RAYS:
        lo, hi = 0.0, end
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if value(C[0] + mid * math.cos(a), C[1] + mid * math.sin(a)) > z else (lo, mid)
        pts.append((C[0] + lo * math.cos(a), C[1] + lo * math.sin(a)))
    return pts


for a, end in RAYS:
    along = [value(C[0] + end * s / 60 * math.cos(a), C[1] + end * s / 60 * math.sin(a)) for s in range(61)]
    assert all(p >= q - 2e-3 for p, q in zip(along, along[1:]))

EDGE = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
ALT = ("An L-shaped region, a square without its upper right quarter. Nine closed curves lie inside each other. The "
       "outer ones follow the boundary into both arms and bend sharply near the corner that points inward. The inner "
       "ones are small ovals round a point near that corner, on the line of symmetry.")


@figure("n9-psv-general", size=(FULL * 0.8, 2.9), aspect="equal", alt=ALT)
def draw(c):
    c.region(EDGE, color="accent", k=0.9)
    for k in range(1, 10):
        c.path(level(k / 10), color="accent", width=0.8, closed=True)
    c.path(EDGE, color="ink", width=1.0, closed=True)
    c.label((1, 1), "(1, 1)", pos="above right", size="footnotesize", gap=2)
    c.label((2, 0), "(2, 0)", pos="below", size="footnotesize", gap=3)
    c.label((0, 0), "(0, 0)", pos="below", size="footnotesize", gap=3)
    c.label((0, 2), "(0, 2)", pos="above", size="footnotesize", gap=3)
