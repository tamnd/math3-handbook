"""C7, Chapter 2, fig:pldy-ellipsoid. One step of the ellipsoid method in the plane.

The program uses the formulas of the step, z' = z - (1/3) Mc / sqrt(cMc) and M' = (4/3)(M - (2/3) Mc cM / (cMc)).
Left: for the unit disk and c = (-1, 0) it checks the center (1/3, 0), the half axes 2/3 and 2/sqrt(3), and that the
new ellipse passes through (1, 0) and (0, +-1). Right: the image under x = Bu + z. It checks that the formulas for the
ellipse with M = BB^T and the row c B^-1 give the same ellipse, that it contains the kept half, and that the triangle
is in the kept half."""

import math

from mhb.figlib import FULL, figure

N = 120
CIRC = [(math.cos(2 * math.pi * k / N), math.sin(2 * math.pi * k / N)) for k in range(N + 1)]
HALF = [(math.cos(math.pi * (k / 60 - 0.5)), math.sin(math.pi * (k / 60 - 0.5))) for k in range(61)]


def step(z, m, c):
    g = [m[0][0] * c[0] + m[0][1] * c[1], m[1][0] * c[0] + m[1][1] * c[1]]
    w = c[0] * g[0] + c[1] * g[1]
    z1 = [z[i] - g[i] / (3 * math.sqrt(w)) for i in (0, 1)]
    m1 = [[4 / 3 * (m[i][j] - 2 / 3 * g[i] * g[j] / w) for j in (0, 1)] for i in (0, 1)]
    return z1, m1


def level(z, m, x):
    d = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    a, b = x[0] - z[0], x[1] - z[1]
    return (m[1][1] * a * a - 2 * m[0][1] * a * b + m[0][0] * b * b) / d


Z1, M1 = step((0, 0), ((1, 0), (0, 1)), (-1, 0))
assert abs(Z1[0] - 1 / 3) < 1e-12 and abs(Z1[1]) < 1e-12
assert abs(M1[0][0] - 4 / 9) < 1e-12 and abs(M1[1][1] - 4 / 3) < 1e-12 and abs(M1[0][1]) < 1e-12
assert all(abs(level(Z1, M1, p) - 1) < 1e-12 for p in ((1, 0), (0, 1), (0, -1)))
assert all(level(Z1, M1, p) <= 1 + 1e-12 for p in HALF)
NEW = [(1 / 3 + 2 / 3 * x, 2 / math.sqrt(3) * y) for x, y in CIRC]

B = ((1.25, 0.45), (0.15, 0.80))
Z = (0.2, 0.1)
D = B[0][0] * B[1][1] - B[0][1] * B[1][0]


def to(u):
    return (B[0][0] * u[0] + B[0][1] * u[1] + Z[0], B[1][0] * u[0] + B[1][1] * u[1] + Z[1])


M = [[sum(B[i][k] * B[j][k] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
C = (-B[1][1] / D, B[0][1] / D)                                  # the row (-1, 0) B^-1
Z2, M2 = step(Z, M, C)
assert all(abs(level(Z2, M2, to(p)) - 1) < 1e-9 for p in NEW)
CUT = C[0] * Z[0] + C[1] * Z[1]
K = [(0.75, 0.05), (1.25, 0.25), (0.85, 0.65)]
assert all(C[0] * x + C[1] * y < CUT and level(Z, M, (x, y)) < 1 and level(Z2, M2, (x, y)) < 1 for x, y in K)

ALT = ("Two panels. (a) A unit circle with its right half tinted, and a thick ellipse with the center (1/3, 0) that "
       "contains the half disk and passes through (1, 0), (0, 1) and (0, -1). (b) The same picture after an affine "
       "map: a slanted ellipse, a dashed line through its center, a thick ellipse around the tinted half, and a "
       "small triangle K inside.")


@figure("c7-pldy-ellipsoid", size=(FULL, 2.6), panels=2, alt=ALT)
def ellipsoid(a, b):
    a.view(-1.25, 1.45, -1.3, 1.3)
    a.region(HALF, color="accent", k=0.85)
    a.polyline(CIRC, color="muted", width=0.8)
    a.segment((0, -1), (0, 1), color="ink", width=0.9, dash="dashed")
    a.polyline(NEW, color="accent", width=1.7)
    a.point((0, 0), color="ink", label="0", pos="left", size="footnotesize")
    a.point((1 / 3, 0), color="accent", label=r"(\frac{1}{3}, 0)", pos="right", size="footnotesize")
    for p in ((1, 0), (0, 1), (0, -1)):
        a.point(p, color="ink", r=1.4)
    a.caption = "the unit disk"
    b.view(-1.45, 1.95, -1.25, 1.5)
    b.region([to(p) for p in HALF], color="accent", k=0.85)
    b.polyline([to(p) for p in CIRC], color="muted", width=0.8)
    b.segment(to((0, -1.35)), to((0, 1.35)), color="ink", width=0.9, dash="dashed")
    b.polyline([to(p) for p in NEW], color="accent", width=1.7)
    b.polygon(K, fill="white", color="ink", width=0.9)
    b.label((0.94, 0.30), "K", pos="center", size="footnotesize")
    b.point(Z, color="ink", label="z", pos="left", size="footnotesize")
    b.point(tuple(Z2), color="accent", label="z'", pos="below", size="footnotesize")
    b.caption = "after an affine map"
