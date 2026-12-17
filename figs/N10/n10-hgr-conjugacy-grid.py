"""N10, Chapter 2, fig:hgr-conjugacy-grid. A square grid and its image under the Hartman-Grobman conjugacy.

The map is f(z) = (x/2, 3y) + 0.2 chi(|z|) (y^2, x^2), with the cut-off chi of prop:hgr-cutoff (1 for s <= 1, 0 for
s >= 2, 1 - 3(s-1)^2 + 2(s-1)^3 in between). The conjugacy h = I + u with h(f(z)) = A h(z), A = diag(1/2, 3), is
evaluated as in alg:hgr-conjugacy (the Go function Conjugacy of examples/N10/linearize, ported here): the unstable
part of u sums F1 over the forward orbit, the stable part sums F0 over the backward orbit. The program checks the
residual |h(f(z)) - A h(z)| on the grid of step 0.15 in [-1.5, 1.5]^2, as the Go test does, and checks h(0) = 0.
"""

import math

from mhb.figlib import FULL, figure, style

LS, LU = 0.5, 3.0
N = 40


def chi(s):
    if s <= 1:
        return 1.0
    if s >= 2:
        return 0.0
    t = s - 1
    return 1 - 3 * t * t + 2 * t * t * t


def F(z):
    b = 0.2 * chi(math.hypot(z[0], z[1]))
    return (b * z[1] * z[1], b * z[0] * z[0])


def f(z):
    r = F(z)
    return (LS * z[0] + r[0], LU * z[1] + r[1])


def finv(z):
    w = (z[0] / LS, z[1] / LU)
    for _ in range(200):
        r = F(w)
        v = ((z[0] - r[0]) / LS, (z[1] - r[1]) / LU)
        d = max(abs(v[0] - w[0]), abs(v[1] - w[1]))
        w = v
        if d <= 1e-15 * (1 + abs(w[0]) + abs(w[1])):
            break
    return w


def h(z, n=N):
    u0 = u1 = 0.0
    w, q = z, 1 / LU
    for _ in range(n):
        u1 += F(w)[1] * q
        w, q = f(w), q / LU
        if abs(w[1]) > 1e6:  # far out F vanishes, and the rest of the series is zero
            break
    w, p = z, 1.0
    for _ in range(n):
        w = finv(w)
        u0 -= p * F(w)[0]
        p *= LS
        if abs(w[0]) > 1e6:
            break
    return (z[0] + u0, z[1] + u1)


def residual(z):
    a, b = h(f(z)), h(z)
    return max(abs(a[0] - LS * b[0]), abs(a[1] - LU * b[1]))


assert h((0.0, 0.0)) == (0.0, 0.0)
WORST = max(residual((0.15 * i, 0.15 * j)) for i in range(-10, 11) for j in range(-10, 11))
assert WORST < 1e-12, WORST

W = 2.4
TICKS = [k * 0.3 for k in range(-8, 9)]
SAMPLES = [k * 0.08 for k in range(-30, 31)]
VLINES = [[(x, y) for y in SAMPLES] for x in TICKS]
HLINES = [[(x, y) for x in SAMPLES] for y in TICKS]
IV = [[h(p) for p in L] for L in VLINES]
IH = [[h(p) for p in L] for L in HLINES]
# h moves points by a small amount, and not at all far from the disc of radius 2 along both axes
assert max(math.dist(p, q) for L, M in zip(VLINES + HLINES, IV + IH) for p, q in zip(L, M)) < 0.5
CIRCLE = [(2 * math.cos(2 * math.pi * k / 120), 2 * math.sin(2 * math.pi * k / 120)) for k in range(121)]

ALT = ("Two square panels. Left: a square grid of horizontal and vertical lines with a dashed circle of radius 2 "
       "about the origin. Right: the image of the grid under the conjugacy h. The lines are still nearly straight "
       "far from the circle, and they bend inside it and along the axes, where orbits pass through the disc.")


@figure("n10-hgr-conjugacy-grid", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def grid(a, b):
    for c, lines in ((a, VLINES + HLINES), (b, IV + IH)):
        c.view(-W, W, -W, W)
        for L in lines:
            c.path(L, color="muted", width=style.CTRL)
        c.path(CIRCLE, color="accent", width=style.VECTOR, dash="dashed")
        c.point((0, 0), r=1.4)
    a.caption = "a grid"
    b.caption = "its image under $h$"
