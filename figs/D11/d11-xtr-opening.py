"""D11, Chapter 4, fig:xtr-opening. Seven points of a triangle, the nine lines they span, and the closest pair of a
point and a line.

The points are the corners of the triangle (0, 0), (6, 0), (3, 5), the midpoints of its sides and its centroid G.
The method: the program finds all lines through two or more of the points with exact fractions: six lines hold
three points (the sides and the medians) and three hold two (the lines through two midpoints). Over all pairs of a
point and a line that misses it, the least distance is 5/6, reached only by G and the line through the midpoints of
the two upper sides, and that line holds exactly two of the points, as Kelly's proof says it must.
"""

from fractions import Fraction as Fr
from itertools import combinations

from mhb.figlib import FULL, figure

A, B, C = (Fr(0), Fr(0)), (Fr(6), Fr(0)), (Fr(3), Fr(5))


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
MC, MA, MB = mid(A, B), mid(B, C), mid(C, A)
S = [A, B, C, MC, MA, MB, G]


def cross(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


LINES = []
for p, q in combinations(S, 2):
    on = frozenset(r for r in S if cross(p, q, r) == 0)
    if on not in LINES:
        LINES.append(on)
assert len(LINES) == 9 and sorted(len(l) for l in LINES) == [2, 2, 2, 3, 3, 3, 3, 3, 3]


def dist2(P, line):
    p, q = sorted(line)[:2]
    return cross(p, q, P) ** 2 / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)


PAIRS = sorted((dist2(P, l), P, l) for l in LINES for P in S if P not in l)
D2, P0, L0 = PAIRS[0]
assert D2 == Fr(25, 36) and PAIRS[1][0] > D2
assert P0 == G and L0 == frozenset({MA, MB}) and len(L0) == 2
FOOT = (G[0], MA[1])

ALT = ("A triangle with its three medians meeting at the centroid P. The midpoints of the sides are marked, with the "
       "three lines through two of them. The line l through the midpoints of the two upper sides is drawn thick, the "
       "other two are dashed, and a short segment with a right angle mark joins P to l: P and this line are the "
       "closest pair of a point and a line.")


def f(p):
    return (float(p[0]), float(p[1]))


@figure("d11-xtr-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    k = 0.45
    sc = lambda p: (k * float(p[0]), k * float(p[1]))
    for l in LINES:
        pts = sorted(l)
        if len(l) == 3:
            c.segment(sc(pts[0]), sc(pts[-1]), color="ink", width=0.7)
        else:
            p, q = map(sc, pts)
            dx, dy = q[0] - p[0], q[1] - p[1]
            t = 0.35
            thick = l == L0
            c.segment((p[0] - t * dx, p[1] - t * dy), (q[0] + t * dx, q[1] + t * dy),
                      color="accent" if thick else "muted", width=1.3 if thick else 0.6, dash="solid" if thick else "dashed")
    for p in S:
        c.point(sc(p), r=2.0)
    c.segment(sc(G), sc(FOOT), color="accent", width=1.0)
    c.right_angle(sc(FOOT), sc(MA), sc(G), s=4.0)
    c.label(sc(G), "P", pos="right", size="footnotesize", gap=6)
    c.label((k * (float(MA[0]) + 0.35 * 3), k * float(MA[1])), r"\ell", pos="right", size="footnotesize")
