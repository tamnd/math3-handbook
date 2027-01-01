"""G25, Chapter 3, fig:vebl-central. The proof of thm:vebl-central with two planes E and F through the line m = CA.

A point of the page E is given by its distance r from m and its height z, and in the same way for F. The plane H has the
height 0. The program computes Q', R', X, Y and Z in the space, and checks that X, Y and Z are on one line of H.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(p, q, r, s):
    k, m = line(p, q), line(r, s)
    d = k[0] * m[1] - k[1] * m[0]
    return ((k[1] * m[2] - k[2] * m[1]) / d, (k[2] * m[0] - k[0] * m[2]) / d)


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def through(a, pts, ext=0.0, **kw):
    """Draw the segment that contains the given points of one line, a little longer at both ends."""
    pts = sorted((float(p[0]), float(p[1])) for p in pts)
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    u = (ext * (x1 - x0) / n, ext * (y1 - y0) / n)
    a.segment((x0 - u[0], y0 - u[1]), (x1 + u[0], y1 + u[1]), **kw)


def dots(a, *items, color="ink", r=2.0):
    for p, name, pos in items:
        a.point((float(p[0]), float(p[1])), name, pos=pos, r=r, color=color)


E, G = (F(-1), F(1, 5)), (F(1), F(1, 4))  # the directions of the two pages in H
C, A, B = (F(0), F(23, 5)), (F(0), F(17, 5)), (F(0), F(8, 5))
GROUND = ((F(0), F(0)), (F(1), F(0)))
Q, R = (F(4, 5), F(29, 10)), (F(8, 5), F(6, 5))
X, Y = meet(A, Q, *GROUND), meet(A, R, *GROUND)
Q1, R1 = meet(C, Q, B, X), meet(C, R, B, Y)


def space(page, p):
    return (page[0] * p[0], page[1] * p[0], p[1])


def at_ground(u, v):
    k = u[2] / (u[2] - v[2])
    return tuple(u[i] + k * (v[i] - u[i]) for i in range(3))


Z = at_ground(space(E, Q), space(G, R))
assert Z == at_ground(space(E, Q1), space(G, R1)) and Z[2] == 0
assert det(space(E, X)[:2], space(G, Y)[:2], Z[:2]) == 0


def see(p):
    """The picture of a point of the space: H is seen from above, as a flat strip."""
    return (float(p[0] + F(1, 4) * p[1]), float(p[2] - F(9, 5) * p[1]))


ALT = ("Two planes like the pages of a book, joined in the line m with the points C, A and B, stand on a plane H. The left "
       "page has Q and Q' on a line through C, the right page has R and R'. The sides of the triangles AQR and BQ'R' meet "
       "in X, Y and Z on a coloured line in H.")


@figure("g25-vebl-central", size=(FULL * 0.97, 3.6), alt=ALT)
def plot(a):
    e, f = (lambda p: see(space(E, p))), (lambda p: see(space(G, p)))
    a.region([see(p) for p in ((-6, 2.05, 0), (4.4, 2.05, 0), (4.4, -0.35, 0), (-6, -0.35, 0))], color="muted")
    a.region([e((0, 0)), e((0, 4.9)), e((5.9, 4.9)), e((5.9, 0))], color="light")
    a.region([f((0, 0)), f((0, 4.9)), f((3.1, 4.9)), f((3.1, 0))], color="light")
    c, p, b = e(C), e(A), e(B)
    q, r, q1, r1, x, y, z = e(Q), f(R), e(Q1), f(R1), e(X), f(Y), see(Z)
    a.segment(e((0, 0)), e((0, 4.9)), width=1.3)
    for t in ((c, q1), (c, r1)):
        a.segment(*t, color="muted", width=0.7)
    for t in ((p, x), (b, x), (p, y), (b, y)):
        a.segment(*t, width=1.0)
    a.segment(q, z, width=1.0, dash="dashed")
    a.segment(q1, z, width=1.0, dash="dashed")
    through(a, (x, y, z), ext=0.3, color="accent", width=1.7)
    dots(a, (c, "C", "right"), (p, "A", "right"), (b, "B", "above left"), (q, "Q", "above left"), (q1, "Q'", "below"),
         (r, "R", "right"), (r1, "R'", "below left"))
    dots(a, (x, "X", "below"), (y, "Y", "below"), (z, "Z", "below"), color="accent", r=2.3)
    a.label(see((-5.7, 1.85, 0)), "H", pos="right", color="muted")
