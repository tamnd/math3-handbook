"""N8, Chapter 6, fig:plch-extension. The extension of the transform from S(R^n) to L^2(R^n), as a diagram.

Two ovals stand for L^2(R^n), each with a smaller dashed oval for the dense subspace S(R^n). Points f_1, f_2, f_3
of S(R^n) approach a point f of L^2(R^n) outside S(R^n), and their transforms approach F f in the right oval. The
right picture is the mirror image of the left one, so the distances 1, 1/2, 1/4 (times 1.6) from f_k to f are the
distances from the transform of f_k to F f (the transform keeps distances). The program checks these distances,
that f_1, f_2, f_3 lie inside the small oval and f outside it but inside the large one, in both pictures, and that
the arrows start and end at the points they join.
"""

import math

from mhb.figlib import FULL, figure

LEFT, RIGHT = (0.0, 0.0), (5.2, 0.0)
BIG = (2.0, 1.15)                  # half-axes of the L^2 ovals
SMALL = (-0.35, -0.2, 1.4, 0.62)   # centre offset and half-axes of the S ovals, for the left picture
F_AT, ANG, D = (1.25, -0.05), 0.12, 1.6


def mirror(p, c):
    """The point p of the left picture, reflected into the picture centred at c."""
    return (c[0] - p[0], c[1] + p[1]) if c != LEFT else p


def chain(c):
    """f_1, f_2, f_3, f in the picture centred at c."""
    fx, fy = F_AT
    pts = [(fx - D / 2 ** k * math.cos(ANG), fy - D / 2 ** k * math.sin(ANG)) for k in range(3)] + [(fx, fy)]
    return [mirror(p, c) for p in pts]


def inside(p, cx, cy, rx, ry):
    return ((p[0] - cx) / rx) ** 2 + ((p[1] - cy) / ry) ** 2 < 1


P, Q = chain(LEFT), chain(RIGHT)
for pts, c, sgn in ((P, LEFT, 1), (Q, RIGHT, -1)):
    sx, sy, rx, ry = c[0] + sgn * SMALL[0], c[1] + SMALL[1], SMALL[2], SMALL[3]
    assert all(inside(p, sx, sy, rx, ry) for p in pts[:3]) and not inside(pts[3], sx, sy, rx, ry)
    assert all(inside(p, c[0], c[1], *BIG) for p in pts)
    for k in range(3):
        assert abs(math.dist(pts[k], pts[3]) - D / 2 ** k) < 1e-12
assert all(abs(math.dist(P[k], P[3]) - math.dist(Q[k], Q[3])) < 1e-12 for k in range(3))


def bezier(p0, p1, p2, p3, n=80):
    out = []
    for j in range(n + 1):
        t = j / n
        out.append(tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
                         for a, b, c, d in zip(p0, p1, p2, p3)))
    return out


ARC = bezier(P[0], (P[0][0] + 0.4, 1.9), (Q[0][0] - 0.4, 1.9), Q[0])
assert ARC[0] == P[0] and math.dist(ARC[-1], Q[0]) < 1e-12

ALT = ("A diagram of two ovals, each labelled L^2(R^n), with a smaller dashed oval inside labelled S(R^n). In the "
       "left oval three points f_1, f_2, f_3 inside S(R^n) approach a point f that lies in L^2(R^n) but outside "
       "S(R^n). The right oval is the mirror image, with the transforms of f_1, f_2, f_3 approaching the point F f "
       "outside S(R^n). A solid arc labelled F runs from f_1 to its transform, and a dashed arrow runs from f to F f.")


def oval(c, cx, cy, rx, ry, **kw):
    pts = [(cx + rx * math.cos(2 * math.pi * k / 120), cy + ry * math.sin(2 * math.pi * k / 120)) for k in range(120)]
    c.path(pts, closed=True, **kw)


@figure("n8-plch-extension", size=(FULL * 0.85, 2.2), aspect="equal", alt=ALT)
def extension(c):
    for (cx, cy), sgn in ((LEFT, 1), (RIGHT, -1)):
        oval(c, cx, cy, *BIG, color="ink", width=0.7)
        oval(c, cx + sgn * SMALL[0], cy + SMALL[1], SMALL[2], SMALL[3], color="accent", width=0.7, dash="dashed")
        c.label((cx - sgn * 1.0, cy + 0.68), r"L^2(\mathbb{R}^n)", pos="center", size="scriptsize")
        c.label((cx - sgn * 0.65, cy - 0.52), r"\mathcal{S}(\mathbb{R}^n)", pos="center", size="scriptsize",
                color="accent")
    names = ["f_1", "f_2", "f_3"]
    for i in range(3):
        lw, rw = {0: ("left", "right"), 1: ("above", "above"), 2: ("below left", "below right")}[i]
        c.point(P[i], label=names[i], pos=lw, size="scriptsize")
        c.point(Q[i], label=r"\hat " + names[i], pos=rw, size="scriptsize")
    c.point(P[3], label="f", pos="above", size="scriptsize")
    c.point(Q[3], label=r"\mathcal{F} f", pos="above", size="scriptsize")
    c.path(ARC, color="ink", width=0.8, arrow="->")
    c.label(ARC[len(ARC) // 2], r"\mathcal{F}", pos="above", size="scriptsize")
    c.arrow(P[3], Q[3], dash="dashed", color="accent")
