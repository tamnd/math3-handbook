"""P4, Chapter 3, fig:drift-test-function. The test function |x|^(-1/2) on Z^3 and the signs of two drifts.

Panel (a): the values of f(x) = |x|^(-1/2), f(0) = 1, at the points (a, b, 0) with |a|, |b| <= 6, drawn as a surface
over this slice by a parallel projection. Dots mark 0 and three of the points of the form (2, 0, 0); the fourth
point of this form in the slice is behind the peak. Panel (b): the sign of the drift Pg - g of g(x) = 1/|x|,
g(0) = 1, for the simple random walk on Z^3 at the points of the same slice, a filled dot for a positive drift and a
ring for a negative one and for the drift 0 at the centre. The program computes the drifts in the cube |x_i| <= 12.
It checks that the drift of f is negative except at 0, where it is 0, and at the six points of the form (2, 0, 0),
where it is about 0.0016. It checks that the drift of g is positive at (4, 0, 0) and negative at (2, 2, 2), and
takes both signs with |x| > 8.
"""

import itertools
import math

from mhb.figlib import FULL, figure

M = 6


def power(alpha):
    return lambda x: 1.0 if x == (0, 0, 0) else (x[0] ** 2 + x[1] ** 2 + x[2] ** 2) ** (-alpha / 2)


def drift(f, x):
    s = 0.0
    for i in range(3):
        for e in (1, -1):
            y = list(x)
            y[i] += e
            s += f(tuple(y))
    return s / 6 - f(x)


F, G = power(0.5), power(1.0)
CUBE = list(itertools.product(range(-12, 13), repeat=3))
BAD = {x for x in CUBE if drift(F, x) >= 0}
SIX = {tuple(2 * s if j == i else 0 for j in range(3)) for i in range(3) for s in (1, -1)}
assert BAD == SIX | {(0, 0, 0)} and abs(drift(F, (2, 0, 0)) - 0.0016) < 5e-5
assert drift(G, (4, 0, 0)) > 0 > drift(G, (2, 2, 2))
FAR = [drift(G, x) for x in CUBE if sum(t * t for t in x) > 64]
assert min(FAR) < 0 < max(FAR)

assert [(x, y) for x in range(-M, M + 1) for y in range(-M, M + 1) if abs(drift(G, (x, y, 0))) < 1e-9] == [(0, 0)]

if __name__ == "__main__":
    print(f"drift of g at (4,0,0) {drift(G, (4, 0, 0)):.5f}, at (2,2,2) {drift(G, (2, 2, 2)):.5f}")

ALT = ("Two panels. (a) A surface over a grid, flat at the height 1 over the centre and its four neighbours, which "
       "falls to about 0.34 at the corners, with dots at the centre and at three points two steps from it. "
       "(b) A grid of 13 by 13 signs: filled dots along the two axes and next to them, rings in four regions "
       "around the diagonals and at the centre.")


def proj(x, y, z):
    t = math.radians(28)
    u = x * math.cos(t) - y * math.sin(t)
    v = x * math.sin(t) + y * math.cos(t)
    return (u, 0.42 * v + 7.5 * z)


@figure("p4-drift-test-function", size=(FULL, 2.4), panels=2, ratios=(1.5, 1), share=False, alt=ALT)
def slice_surface(a, b):
    for y in range(M - 1, -M - 1, -1):
        for x in range(M - 1, -M - 1, -1):
            pts = [proj(u, v, F((u, v, 0))) for u, v in ((x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1))]
            a.region(pts, color="series1", k=0.82, edge="series1", width=0.35)
    for u, v in ((0, 0), (2, 0), (-2, 0), (0, -2)):
        a.point(proj(u, v, F((u, v, 0))), color="series2", r=1.8)
    a.label(proj(0, 0, 1.06), r"f(0) = 1", pos="above", size="footnotesize")
    a.caption = r"$f(x) = |x|^{-1/2}$ on the slice $x_3 = 0$"
    b.view(-M - 0.8, M + 0.8, -M - 0.8, M + 0.8)
    for x in range(-M, M + 1):
        for y in range(-M, M + 1):
            d = drift(G, (x, y, 0))
            if d > 1e-12:
                b.point((x, y), color="series2", r=1.8)
            else:
                b.point((x, y), color="series1", r=1.3, hollow=True)
    b.caption = r"sign of the drift of $|x|^{-1}$"
