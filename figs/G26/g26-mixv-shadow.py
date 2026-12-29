"""G26, Chapter 6, fig:mixv-shadow. The unit cube and its shadows on the planes orthogonal to e3, (1, 1, 0) and
(1, 1, 1).

The program projects the eight corners, takes the convex hull, and checks that the shadow orthogonal to the unit
vector u has the area |u1| + |u2| + |u3|: the areas are 1, sqrt 2 and sqrt 3. It also checks the mean 3/2 of this
area over the sphere by a quadrature in the angles.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure

CORNERS = [tuple(float(c) for c in p) for p in product((0, 1), repeat=3)]
DIRS = [(0.0, 0.0, 1.0), (1.0, 1.0, 0.0), (1.0, 1.0, 1.0)]


def unit(v):
    r = math.sqrt(sum(c * c for c in v))
    return tuple(c / r for c in v)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def basis(u):
    w = (1.0, 0.0, 0.0) if abs(u[0]) < 0.9 else (0.0, 1.0, 0.0)
    e1 = unit(cross(u, w))
    return e1, cross(u, e1)


def hull(pts):
    pts = sorted(set((round(x, 12), round(y, 12)) for x, y in pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out

    return half(pts)[:-1] + half(pts[::-1])[:-1]


def area(pts):
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))


def shadow(u):
    e1, e2 = basis(u)
    c = (0.5, 0.5, 0.5)
    pts = [(sum((p[i] - c[i]) * e1[i] for i in range(3)), sum((p[i] - c[i]) * e2[i] for i in range(3))) for p in CORNERS]
    return hull(pts)


SHADOWS = []
for d in DIRS:
    u = unit(d)
    s = shadow(u)
    assert math.isclose(area(s), sum(abs(c) for c in u))
    SHADOWS.append(s)
assert [len(s) for s in SHADOWS] == [4, 4, 6]
assert math.isclose(area(SHADOWS[2]), math.sqrt(3)) and math.isclose(area(SHADOWS[1]), math.sqrt(2))

# mean of |u1| + |u2| + |u3| over the sphere, midpoint rule in (z, phi): d sigma = dz dphi
m = 400
mean = 0.0
for i in range(m):
    z = -1 + (i + 0.5) * 2 / m
    r = math.sqrt(1 - z * z)
    for k in range(m):
        ph = (k + 0.5) * 2 * math.pi / m
        mean += abs(r * math.cos(ph)) + abs(r * math.sin(ph)) + abs(z)
mean /= m * m
assert abs(mean - 1.5) < 1e-3, mean

ALT = ("Four panels. First: the unit cube in space with an arrow along its long diagonal. Then three shadows of the "
       "cube, each with its area written inside: a unit square, a rectangle with sides 1 and the square root of 2, and "
       "a regular hexagon with area the square root of 3.")

FACES = [[p for p in CORNERS if p[i] == v] for i in range(3) for v in (0.0, 1.0)]


def order(face):
    c = [sum(p[i] for p in face) / 4 for i in range(3)]
    i = next(k for k in range(3) if all(p[k] == face[0][k] for p in face))
    a, b = [k for k in range(3) if k != i]
    return sorted(face, key=lambda p: math.atan2(p[b] - c[b], p[a] - c[a]))


@figure("g26-mixv-shadow", size=(FULL, 1.55), panels=4, share=False, ratios=(1.0, 1.0, 1.0, 1.0), view=(-58.0, 22.0), alt=ALT)
def shadowfig(a, b, c, d):
    for f in FACES:
        a.polygon3(order(f), fill="light", k=0.6, opacity=0.6, edge="ink", width=0.6)
    a.arrow3((1.0, 1.0, 1.0), (1.55, 1.55, 1.55), color="accent", label="u", pos="right")
    labels = ["1", r"\sqrt{2}", r"\sqrt{3}"]
    for ax, s, lab in zip((b, c, d), SHADOWS, labels):
        ax.view(-0.95, 0.95, -0.95, 0.95)  # one scale for the three shadows
        ax.region(s, color="accent", k=0.45, edge="ink")
        ax.label((0.0, 0.0), lab, pos="center", size="footnotesize")
