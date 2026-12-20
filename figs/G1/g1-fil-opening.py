"""G1, Chapter 8, fig:fil-opening. A net indexed by the neighbourhoods of a point p, ordered by reverse inclusion.

Five neighbourhoods of p of different shapes are nested: a rounded rectangle U_1, an ellipse U_2, a disc U_3, a
square U_4 and a small disc U_5. Each later set lies inside the earlier one, so it is a later index in the order of
thm:fil-closure-nets. In each U_i the net has a point x_{U_i}, drawn in U_i and outside U_{i+1}. The program checks,
by sampling the boundaries, that each set lies inside the one before it, that p lies in all of them, and that each
point x_{U_i} lies in U_i and not in U_{i+1}.
"""

import math

from mhb.figlib import FULL, figure

P = (3.6, 1.7)
RECT = (0.0, 0.0, 6.0, 3.4, 0.35)                  # x0, y0, x1, y1, corner radius
ELL = ((3.35, 1.7), 2.15, 1.35)                    # centre, half axes
DISC = (3.6, 1.75, 0.95)
SQ = (3.62, 1.68, 0.48)                            # centre and half side
SMALL = (3.6, 1.7, 0.17)


def in_rect(q):
    x0, y0, x1, y1, r = RECT
    if not (x0 <= q[0] <= x1 and y0 <= q[1] <= y1):
        return False
    cx = min(max(q[0], x0 + r), x1 - r)
    cy = min(max(q[1], y0 + r), y1 - r)
    return math.hypot(q[0] - cx, q[1] - cy) <= r + 1e-9


def in_ell(q):
    (cx, cy), a, b = ELL
    return ((q[0] - cx) / a) ** 2 + ((q[1] - cy) / b) ** 2 <= 1


def in_disc(d):
    return lambda q: math.hypot(q[0] - d[0], q[1] - d[1]) <= d[2]


def in_sq(q):
    return abs(q[0] - SQ[0]) <= SQ[2] and abs(q[1] - SQ[1]) <= SQ[2]


def ell_pts(n=120):
    (cx, cy), a, b = ELL
    return [(cx + a * math.cos(t), cy + b * math.sin(t)) for t in (2 * math.pi * k / n for k in range(n))]


def disc_pts(d, n=120):
    return [(d[0] + d[2] * math.cos(t), d[1] + d[2] * math.sin(t)) for t in (2 * math.pi * k / n for k in range(n))]


def sq_pts():
    x, y, h = SQ
    return [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]


def sq_edge(n=40):
    c = sq_pts()
    return [(c[i][0] + (c[(i + 1) % 4][0] - c[i][0]) * k / n, c[i][1] + (c[(i + 1) % 4][1] - c[i][1]) * k / n)
            for i in range(4) for k in range(n)]


TESTS = [in_rect, in_ell, in_disc(DISC), in_sq, in_disc(SMALL)]
EDGES = [None, ell_pts(), disc_pts(DISC), sq_edge(), disc_pts(SMALL)]
for k in range(1, 5):
    assert all(TESTS[k - 1](q) for q in EDGES[k]), k
assert all(t(P) for t in TESTS)
XS = [(0.75, 2.75), (1.75, 0.95), (2.95, 2.25), (3.88, 1.38)]
for k, q in enumerate(XS):
    assert TESTS[k](q) and not TESTS[k + 1](q), k
ALT = ("Five nested sets around a point p: a large rounded rectangle, an ellipse inside it, a disc inside the ellipse, "
       "a square inside the disc and a tiny disc round p. The sets are tinted darker from the outside in. In the "
       "part of each set outside the next one lies a dot, labelled x with the index U 1, U 2, U 3 and U 4. The dots "
       "come closer to p as the sets shrink.")


@figure("g1-fil-opening", size=(FULL * 0.8, 2.1), alt=ALT)
def opening(c):
    x0, y0, x1, y1, r = RECT
    c.rounded_rect(x0, y0, x1, y1, r=r, color="accent", width=0.7)
    c.region(ell_pts(), color="accent", k=0.9, edge="accent")
    c.region(disc_pts(DISC), color="accent", k=0.8, edge="accent")
    c.region(sq_pts(), color="accent", k=0.68, edge="accent")
    c.region(disc_pts(SMALL), color="accent", k=0.5, edge="accent")
    c.label((x0 + 0.25, y1 - 0.3), "U_1", pos="center", size="footnotesize", color="accent")
    c.label((1.45, 2.55), "U_2", pos="center", size="footnotesize", color="accent")
    c.label((3.6, 2.92), "U_3", pos="center", size="footnotesize", color="accent")
    c.label((3.62, 2.32), "U_4", pos="center", size="footnotesize", color="accent")
    # x_U2 sits near the ellipse edge and x_U4 near the square edge, so their labels go inside
    for k, (q, pos) in enumerate(zip(XS, ("below", "above right", "below", "left"))):
        c.point(q, rf"x_{{U_{k + 1}}}", pos=pos, size="scriptsize")
    c.point(P, r=1.4)
    c.label((P[0] - 0.08, P[1] + 0.05), "p", pos="above left", size="scriptsize")
