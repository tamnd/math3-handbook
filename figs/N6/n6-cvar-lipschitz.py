"""N6, Chapter 11, fig:cvar-lipschitz. A null set covered by small squares, and the cover of its image.

The set N is the segment [0.25, 1.25] x {0.5}. The map psi(x, y) = (x, y + 0.25 sin(2 pi x)) has
D psi = [[1, 0], [(pi/2) cos(2 pi x), 1]], so it is Lipschitz with the constant L = (a + sqrt(a^2 + 4)) / 2 for
a = pi/2, the largest singular value of [[1, 0], [a, 1]], about 2.057. Left: N covered by k = 8 squares Q_j of side
s = 1/8, total area 1/8. Right: the curve psi(N), the images psi(Q_j) shaded, and the squares of side L sqrt(2) s
about the points psi(c_j), with c_j the centre of Q_j. Each psi(Q_j) lies in its square, since psi(Q_j) lies in
the disc of radius L sqrt(2) s / 2 about psi(c_j). The total area of the squares is 2 L^2 / k, about 1.06.

The program checks L, the inclusions on the boundary of each Q_j, and the total area.
"""

import math

from mhb.figlib import FULL, figure

A = math.pi / 2
L = (A + math.sqrt(A * A + 4)) / 2
K, s = 8, 1 / 8
X0 = 0.25


def psi(x, y):
    return (x, y + 0.25 * math.sin(2 * math.pi * x))


def bnd(j, n=24):
    x0, y0 = X0 + j * s, 0.5 - s / 2
    pts = []
    for (ax, ay), (bx, by) in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))):
        pts += [(x0 + s * (ax + (bx - ax) * t / n), y0 + s * (ay + (by - ay) * t / n)) for t in range(n)]
    return pts


assert abs(L - 2.057) < 1e-3
for j in range(K):
    c = psi(X0 + (j + 0.5) * s, 0.5)
    for p in bnd(j):
        q = psi(*p)
        assert math.hypot(q[0] - c[0], q[1] - c[1]) <= L * math.sqrt(2) * s / 2 + 1e-12
total = K * (L * math.sqrt(2) * s) ** 2
for j in range(K):
    cx, cy = psi(X0 + (j + 0.5) * s, 0.5)
    h = L * math.sqrt(2) * s / 2
    assert cx - h > 0.1 and cy - h > 0.05 and cx + h < 1.4
assert abs(total - 2 * L * L / K) < 1e-12 and abs(total - 1.058) < 1e-3

ALT = ("Two panels. Left: a horizontal segment covered by a row of 8 small squares. Right: its image, one period "
       "of a sine curve, with the images of the 8 squares, which are sheared, and 8 larger squares that cover them.")


@figure("n6-cvar-lipschitz", size=(FULL, 2.0), panels=2, share=True, alt=ALT)
def lipschitz(a, b):
    for c in (a, b):
        c.axes(0, 1.4, 0, 1.15, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[0.5, 1], over=0.1)
    for j in range(K):
        x0 = X0 + j * s
        a.region([(x0, 0.5 - s / 2), (x0 + s, 0.5 - s / 2), (x0 + s, 0.5 + s / 2), (x0, 0.5 + s / 2)],
                 color="accent", k=0.5, edge="accent")
        b.region([psi(*p) for p in bnd(j)], color="accent", k=0.5, edge="accent")
        cx, cy = psi(X0 + (j + 0.5) * s, 0.5)
        h = L * math.sqrt(2) * s / 2
        b.polygon([(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)], color="muted",
                  width=0.6, dash="dashed")
    a.segment((X0, 0.5), (X0 + 1, 0.5), color="ink", width=1.2)
    b.function(lambda x: 0.5 + 0.25 * math.sin(2 * math.pi * x), X0, X0 + 1, n=200, color="ink", width=1.2)
    a.caption = r"$N$ and $8$ squares"
    b.caption = r"$\psi(N)$ and the larger squares"
