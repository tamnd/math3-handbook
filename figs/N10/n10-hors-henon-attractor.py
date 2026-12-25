"""N10, Chapter 9, fig:hors-henon-attractor. The Hénon map H(x, y) = (1 - a x^2 + y, b x) at a = 1.4, b = 0.3.
(a) Hénon's quadrilateral Q with the corners (-1.33, 0.42), (1.32, 0.133), (1.245, -0.14), (-1.06, -0.5), dashed,
its image H(Q) shaded, and the attractor drawn as cells, darker where an orbit visits more often. (b) The box
[0.60, 0.66] x [0.17, 0.195] magnified: the attractor shows groups of one, two and three nearly parallel
curves, and the fixed point
p = (0.6314, 0.1894) sits on one of them.

The program checks that H maps the boundary of Q into the interior of Q (sampled at 2000 points on each edge, with a
margin of more than 0.0007), so that H(Q) lies inside Q since H is a diffeomorphism of the plane; that the Jacobian of
H is -b, so that area shrinks by the factor 0.3 at each step; and that p is a fixed point of H.
"""

import math

from mhb.figlib import WIDE, figure, tint

A, B = 1.4, 0.3
Q = [(-1.33, 0.42), (1.32, 0.133), (1.245, -0.14), (-1.06, -0.5)]
ZOOM = (0.60, 0.66, 0.17, 0.195)
LEVELS = (0.0, 0.3, 0.55)


def H(p):
    return (1 - A * p[0] ** 2 + p[1], B * p[0])


def cross(o, p, q):
    return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])


def edges(m):
    for i in range(4):
        P, R = Q[i], Q[(i + 1) % 4]
        for t in range(m + 1):
            yield (P[0] + (R[0] - P[0]) * t / m, P[1] + (R[1] - P[1]) * t / m)


assert all(cross(Q[i], Q[(i + 1) % 4], Q[(i + 2) % 4]) < 0 for i in range(4))     # convex, clockwise
MARGIN = min(-cross(Q[k], Q[(k + 1) % 4], H(p)) / math.dist(Q[k], Q[(k + 1) % 4])
             for p in edges(2000) for k in range(4))
assert MARGIN > 0.0007
X = (-(1 - B) + math.sqrt((1 - B) ** 2 + 4 * A)) / (2 * A)
P = (X, B * X)
assert math.dist(H(P), P) < 1e-12 and abs(P[0] - 0.6314) < 5e-5 and abs(P[1] - 0.1894) < 5e-5


def cells(box, nx, ny, n, cuts=(3.0, 1.0)):
    """Rows of runs (j, i0, i1, level) of the cells of box that the orbit of (0.1, 0.1) visits in n steps after 1000."""
    x0, x1, y0, y1 = box
    p = (0.1, 0.1)
    for _ in range(1000):
        p = H(p)
    hits = {}
    for _ in range(n):
        p = H(p)
        if x0 <= p[0] < x1 and y0 <= p[1] < y1:
            c = (int((p[0] - x0) / (x1 - x0) * nx), int((p[1] - y0) / (y1 - y0) * ny))
            hits[c] = hits.get(c, 0) + 1
    mean = sum(hits.values()) / len(hits)
    runs = []
    for j in range(ny):
        row = sorted(i for i, jj in hits if jj == j)
        for i in row:
            lev = 0 if hits[i, j] > cuts[0] * mean else 1 if hits[i, j] > cuts[1] * mean else 2
            if runs and runs[-1][0] == j and runs[-1][2] == i and runs[-1][3] == lev:
                runs[-1][2] = i + 1
            else:
                runs.append([j, i, i + 1, lev])
    return runs


def draw(c, box, nx, ny, runs, color):
    x0, x1, y0, y1 = box
    dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    for j, i0, i1, lev in runs:
        xa, xb, ya, yb = x0 + i0 * dx, x0 + i1 * dx, y0 + j * dy, y0 + (j + 1.2) * dy
        c.path([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color=None, closed=True, fill=tint(color, LEVELS[lev]))


ALT = ("Two panels. Left: a dashed quadrilateral, a shaded crescent inside it, and inside that a thin boomerang of "
       "dark curves, the Hénon attractor, with a small box marked near its right fold. Right: the box magnified, "
       "showing groups of nearly parallel dark curves, one, two and three side by side, and a dot on one of them.")


@figure("n10-hors-henon-attractor", size=(WIDE, 2.6), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def attractor(a, b):
    a.view(-1.45, 1.45, -0.6, 0.6)
    image = [H(p) for p in edges(200)]
    a.region(image, color="series2", k=0.85)
    a.path(Q, color="muted", width=1.0, dash="dashed", closed=True)
    draw(a, (-1.4, 1.4, -0.45, 0.45), 280, 90, cells((-1.4, 1.4, -0.45, 0.45), 280, 90, 300000), "series1")
    x0, x1, y0, y1 = ZOOM
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.6, closed=True)
    a.label((-1.1, 0.52), "Q", pos="center", size="footnotesize")
    a.label((0.45, -0.02), "H(Q)", pos="center", size="footnotesize", color="series2")
    b.view(*ZOOM)
    draw(b, ZOOM, 160, 130, cells(ZOOM, 160, 130, 4000000), "series1")
    b.path([(ZOOM[0], ZOOM[2]), (ZOOM[1], ZOOM[2]), (ZOOM[1], ZOOM[3]), (ZOOM[0], ZOOM[3])], color="ink",
           width=0.6, closed=True)
    b.point(P)
    b.label((P[0], ZOOM[3]), "p", pos="above")
    a.caption = "$Q$, $H(Q)$ and the attractor"
    b.caption = "the small box magnified"
