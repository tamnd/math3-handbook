"""N6, Chapter 9, fig:radn-hahn. The positive and negative sets of a signed measure in the plane.

nu has the density f = R(theta) - r on [-1, 1]^2, in polar coordinates, with R(theta) = 0.55 + 0.15 cos(3 theta).
The positive set P = {r <= R(theta)} is a rounded triangle, and the negative set N is the rest of the square.
Right: the disc A of radius 0.35 about (0.55, 0.25), with its part in P shaded.

The program computes nu(P) = (1/6) int R^3 dtheta in closed form and checks it, nu(N), nu(A) and nu(A cap P) with
a midpoint sum on a grid of 1000 x 1000 cells.
"""

import math

from mhb.figlib import FULL, figure


def R(t):
    return 0.55 + 0.15 * math.cos(3 * t)


def f(x, y):
    return R(math.atan2(y, x)) - math.hypot(x, y)


CX, CY, RA = 0.55, 0.25, 0.35
n = 1000
h = 2 / n
nuP = nuN = nuA = nuAP = 0.0
for i in range(n):
    x = -1 + (i + 0.5) * h
    for j in range(n):
        y = -1 + (j + 0.5) * h
        v = f(x, y) * h * h
        if v > 0:
            nuP += v
        else:
            nuN += v
        if (x - CX) ** 2 + (y - CY) ** 2 <= RA * RA:
            nuA += v
            if v > 0:
                nuAP += v
# nu(P) = (1/6) int_0^{2 pi} R^3 = (2 pi / 6) (0.55^3 + 3 * 0.55 * 0.15^2 / 2)
exact = 2 * math.pi / 6 * (0.55 ** 3 + 1.5 * 0.55 * 0.15 ** 2)
assert abs(nuP - exact) < 2e-3 and abs(exact - 0.194) < 1e-3, (nuP, exact)
assert abs(nuN + 1.054) < 2e-3, nuN
assert abs(nuA + 0.020) < 2e-3 and abs(nuAP - 0.023) < 2e-3, (nuA, nuAP)
assert nuAP > nuA

ALT = ("Two panels, each a square from -1 to 1. Left: a rounded triangle with three lobes about the centre is shaded "
       "and labelled P; the rest of the square is labelled N. Right: the same triangle outlined, and a disc that "
       "overlaps its right lobe; the part of the disc inside the triangle is shaded.")

TS = [2 * math.pi * k / 360 for k in range(361)]
BOUND = [(R(t) * math.cos(t), R(t) * math.sin(t)) for t in TS]
SQ = [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]


def clip(subject, convex):
    """Sutherland-Hodgman: the part of the polygon subject inside the convex polygon, counterclockwise."""
    out = subject
    m = len(convex)
    for k in range(m):
        (ax, ay), (bx, by) = convex[k], convex[(k + 1) % m]

        def side(pt):
            return (bx - ax) * (pt[1] - ay) - (by - ay) * (pt[0] - ax)

        def cut(u, v):
            su, sv = side(u), side(v)
            t = su / (su - sv)
            return (u[0] + t * (v[0] - u[0]), u[1] + t * (v[1] - u[1]))

        inp, out = out, []
        for i, v in enumerate(inp):
            u = inp[i - 1]
            if side(v) >= 0:
                if side(u) < 0:
                    out.append(cut(u, v))
                out.append(v)
            elif side(u) >= 0:
                out.append(cut(u, v))
    return out


@figure("n6-radn-hahn", size=(FULL, 2.2), panels=2, alt=ALT)
def hahn(p, q):
    for c in (p, q):
        c.aspect = "equal"
        c.path(SQ, color="ink", width=0.6)
    p.region(BOUND, color="accent", k=0.8)
    p.path(BOUND, color="accent", width=1.1)
    p.label((0.0, 0.0), "P", pos="center", size="small")
    p.label((-0.7, 0.75), "N", pos="center", size="small")
    p.caption = r"$P = \{f \ge 0\}$ and $N$"
    q.path(BOUND, color="accent", width=1.1)
    disc = [(CX + RA * math.cos(t), CY + RA * math.sin(t)) for t in TS]
    q.region(clip(BOUND[:-1], disc[:-1]), color="accent", k=0.8)
    q.path(disc, color="ink", width=0.8)
    q.label((CX + 0.2, CY + 0.42), "A", pos="center", size="small")
    q.caption = r"a set $A$ and $A \cap P$"
