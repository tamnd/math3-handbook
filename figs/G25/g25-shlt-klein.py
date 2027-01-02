"""G25, Chapter 7, fig:shlt-klein. A flat pencil [p, W] and its image under the Klein correspondence.

Left: a plane W of P^3(F), drawn as a parallelogram, a point p in W and the line through a and b in W. The lines pa,
pc and pb of the pencil [p, W] go through the points a, c, b of this line, with c = (a + b)/2 in the drawing. Right: a
line of the Klein quadric with the three points kappa(pa), kappa(pc), kappa(pb). The program checks with exact
fractions that a, b and c lie in the parallelogram and that c lies on the segment ab.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

O, U, V = (F(0), F(0)), (F(4), F(0)), (F(3, 2), F(5, 2))    # the parallelogram W
P = (F(2), F(7, 4))
A, B = (F(3, 4), F(1, 2)), (F(7, 2), F(1, 2))
C = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
R0, R1 = (F(8), F(0)), (F(10), F(5, 2))                     # the image line on the right


def inside(q):
    """q = O + s U + t V with 0 < s, t < 1."""
    det = U[0] * V[1] - U[1] * V[0]
    s = ((q[0] - O[0]) * V[1] - (q[1] - O[1]) * V[0]) / det
    t = (U[0] * (q[1] - O[1]) - U[1] * (q[0] - O[0])) / det
    return 0 < s < 1 and 0 < t < 1


assert all(inside(q) for q in (P, A, B, C))
assert (B[0] - A[0]) * (C[1] - A[1]) == (B[1] - A[1]) * (C[0] - A[0])


def f(p):
    return (float(p[0]), float(p[1]))


def beyond(p, q, k):
    return (float(p[0] + k * (q[0] - p[0])), float(p[1] + k * (q[1] - p[1])))


IMAGES = [(R0[0] + (R1[0] - R0[0]) * k, R0[1] + (R1[1] - R0[1]) * k) for k in (F(1, 5), F(1, 2), F(4, 5))]

ALT = ("Left: a plane W drawn as a parallelogram, with a point p and three lines through p in W, which meet a dashed "
       "line of W in the points a, c and b. An arrow marked kappa leads to the right, where a segment carries three "
       "points, the images of the lines pa, pc and pb. Together they are a line of the Klein quadric.")


@figure("g25-shlt-klein", size=(FULL * 0.85, 2.0), alt=ALT)
def plot(a):
    corners = [O, (O[0] + U[0], O[1] + U[1]), (O[0] + U[0] + V[0], O[1] + U[1] + V[1]), (O[0] + V[0], O[1] + V[1])]
    a.region([f(q) for q in corners], color="muted", k=0.88, edge="ink")
    a.label(f(corners[2]), "W", pos="right")
    a.segment(beyond(A, B, -0.1), beyond(A, B, 1.08), color="muted", dash="dashed", width=0.8)
    for q, n, d in ((A, "a", -55), (C, "c", -125), (B, "b", -125)):
        a.segment(f(P), beyond(P, q, 1.18), color="accent", width=1.1)
        a.point(f(q), n, pos=d, r=1.6)
    a.point(f(P), "p", pos="above", r=2.0)
    a.arrow((5.9, 1.3), (7.3, 1.3))
    a.label((6.6, 1.3), r"\kappa", pos="above")
    a.segment(beyond(R0, R1, -0.05), beyond(R0, R1, 1.05), color="accent", width=1.4)
    for q, n in zip(IMAGES, ("pa", "pc", "pb")):
        a.point(f(q), r"\kappa(%s)" % n, pos="right", r=2.0, color="accent")
