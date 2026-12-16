"""G2, Chapter 5, fig:afg-radon. Radon partitions in the plane.

(a) Four points, one inside the triangle of the other three; the inner point is the common point. (b) Four points in convex position: the two diagonals
cross. (c) Five points at the corners of a convex pentagon: the segment 02 crosses the triangle 134. The program finds
each partition from a linear dependence c of the points with sum 0, as in the proof of the theorem, and checks that
the two convex combinations give the same point.
"""

import numpy as np

from mhb.figlib import FULL, figure


def radon(pts):
    """Split pts by the signs of a nonzero c with sum c_i = 0 and sum c_i p_i = 0; return the parts and the point."""
    M = np.vstack([np.array(pts).T, np.ones(len(pts))])
    c = np.linalg.svd(M)[2][-1]
    assert np.allclose(M @ c, 0)
    I = [i for i in range(len(pts)) if c[i] > 1e-12]
    J = [i for i in range(len(pts)) if i not in I]
    s = sum(c[i] for i in I)
    X = sum(c[i] * np.asarray(pts[i]) for i in I) / s
    Y = sum(-c[j] * np.asarray(pts[j]) for j in J) / s
    assert np.allclose(X, Y)
    return I, J, X


A4 = [(0.0, 0.0), (2.0, 0.2), (0.9, 1.7), (0.95, 0.6)]
B4 = [(0.0, 0.0), (1.9, 0.1), (2.1, 1.5), (0.3, 1.7)]
ang = np.radians(90 + 72 * np.arange(5))
C5 = [(np.cos(t), np.sin(t)) for t in ang]
PARTS = [radon(A4), radon(B4)]
assert sorted(map(len, PARTS[0][:2])) == [1, 3] and sorted(map(len, PARTS[1][:2])) == [2, 2]
I5, J5 = [0, 2], [1, 3, 4]
c5 = np.array(C5)

ALT = ("Three panels. Left: four points, one inside the triangle of the other three, which is shaded. Middle: four "
       "points at the corners of a convex quadrilateral, with the two diagonals crossing. Right: five points at the "
       "corners of a regular pentagon, with a shaded triangle on three of them and a segment on the other two that "
       "crosses it.")


def draw(c, pts, I, J, X):
    for part, col in ((I, "series1"), (J, "series2")):
        q = [pts[i] for i in part]
        if len(q) == 3:
            c.region(q, color=col, k=0.75)
            c.polygon(q, color=col, width=0.8)
        elif len(q) == 2:
            c.segment(q[0], q[1], color=col, width=1.0)
        for p in q:
            c.point(p, color=col, r=2.0)
    if not any(np.allclose(X, p) for p in pts):
        c.point(X, color="ink", hollow=True, r=2.2)


@figure("g2-afg-radon", size=(FULL, 1.8), panels=3, alt=ALT)
def radon_fig(a, b, c):
    for canvas, pts, (I, J, X) in ((a, A4, PARTS[0]), (b, B4, PARTS[1])):
        draw(canvas, pts, I, J, X)
    p0, p2 = c5[0], c5[2]
    d = p2 - p0
    # the point where the segment 02 enters the triangle 134: it meets the side 14
    t = np.linalg.solve(np.column_stack([d, -(c5[4] - c5[1])]), c5[1] - p0)
    assert 0 < t[0] < 1 and 0 < t[1] < 1
    draw(c, C5, I5, J5, p0 + t[0] * d)
