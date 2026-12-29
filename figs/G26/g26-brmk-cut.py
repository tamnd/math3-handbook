"""G26, Chapter 5, fig:brmk-cut. The cut of Hadwiger and Ohmann for two unions of boxes in the plane.

A is a union of three boxes and B a union of two boxes, each with disjoint interiors. The line x = c with c = 1
leaves the box P1 of A on its left and the box P2 on its right. It cuts A into A- and A+, and theta is the part of
the area of A to the right of the line. The line x = d cuts the same part theta of the area of B to the right. The
program finds d, checks that A+ + B+ lies in x >= c + d and A- + B- in x <= c + d, and checks the inequality for
the two partial sums: each has an area at least (sqrt(area A') + sqrt(area B'))^2.
"""

import itertools
import math

from mhb.figlib import FULL, figure

# a box is (x0, x1, y0, y1)
A = [(0.0, 1.0, 0.0, 2.0), (1.5, 3.0, 0.5, 1.5), (0.2, 2.6, 2.3, 3.0)]
B = [(0.0, 2.0, 0.0, 1.0), (0.5, 1.5, 1.0, 2.0)]


def area(b):
    return (b[1] - b[0]) * (b[3] - b[2])


def union_area(boxes):
    """The exact area of a union of boxes, by cutting the plane at all box coordinates."""
    xs = sorted({v for b in boxes for v in b[:2]})
    ys = sorted({v for b in boxes for v in b[2:]})
    total = 0.0
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            if any(b[0] <= mx <= b[1] and b[2] <= my <= b[3] for b in boxes):
                total += (x1 - x0) * (y1 - y0)
    return total


def cut(boxes, c):
    """The boxes of the parts x <= c and x >= c; pieces of zero width are dropped."""
    lo = [(b[0], min(b[1], c), b[2], b[3]) for b in boxes if b[0] < c]
    hi = [(max(b[0], c), b[1], b[2], b[3]) for b in boxes if b[1] > c]
    return lo, hi


def disjoint_interiors(boxes):
    return all(p[1] <= q[0] or q[1] <= p[0] or p[3] <= q[2] or q[3] <= p[2]
               for p, q in itertools.combinations(boxes, 2))


def minkowski(P, Q):
    return [(p[0] + q[0], p[1] + q[1], p[2] + q[2], p[3] + q[3]) for p in P for q in Q]


assert disjoint_interiors(A) and disjoint_interiors(B)
C = 1.0
assert A[0][1] <= C <= A[1][0]
AL, AH = cut(A, C)
VA, VB = union_area(A), union_area(B)
THETA = union_area(AH) / VA
assert 0 < THETA < 1 and math.isclose(union_area(AL) + union_area(AH), VA)
assert len(AL) <= len(A) - 1 and len(AH) <= len(A) - 1


def right_part(d):
    return union_area(cut(B, d)[1])


lo, hi = -1.0, 3.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if right_part(mid) > THETA * VB else (lo, mid)
D = (lo + hi) / 2
BL, BH = cut(B, D)
assert math.isclose(union_area(BH), THETA * VB, rel_tol=1e-12)
SL, SH = minkowski(AL, BL), minkowski(AH, BH)
assert all(b[1] <= C + D + 1e-12 for b in SL) and all(b[0] >= C + D - 1e-12 for b in SH)
for P, Q, S in ((AL, BL, SL), (AH, BH, SH)):
    assert union_area(S) >= (math.sqrt(union_area(P)) + math.sqrt(union_area(Q))) ** 2
assert union_area(minkowski(A, B)) >= union_area(SL) + union_area(SH) - 1e-12


def rect(b):
    return [(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])]


ALT = ("Three panels. Left: a set A made of three boxes, cut by a vertical line x = c into a left part A minus and a "
       "right part A plus. Middle: a set B made of two boxes, cut by a vertical line x = d so that the right part B "
       "plus holds the same share of the area. Right: the sums of the left parts and of the right parts, made of "
       "boxes, on the two sides of the vertical line x = c + d.")


@figure("g26-brmk-cut", size=(FULL, 2.6), panels=3, cols=3, ratios=(1, 0.8, 1.8), alt=ALT)
def cutfig(a, b, s):
    a.view(-0.4, 3.4, -0.7, 3.6)
    for box in AL:
        a.region(rect(box), color="muted", edge="ink")
    for box in AH:
        a.region(rect(box), color="accent", edge="accent")
    a.segment((C, -0.3), (C, 3.3), dash="dashed")
    a.label((C, -0.3), "x = c", pos="below")
    a.label((0.5, 1.0), "A^-", pos="center")
    a.label((2.25, 1.0), "A^+", pos="center")
    b.view(-0.4, 2.4, -0.7, 3.6)
    for box in BL:
        b.region(rect(box), color="muted", edge="ink")
    for box in BH:
        b.region(rect(box), color="accent", edge="accent")
    b.segment((D, -0.3), (D, 2.6), dash="dashed")
    b.label((D, -0.3), "x = d", pos="below")
    b.label((0.6, 0.5), "B^-", pos="center")
    b.label((1.68, 0.5), "B^+", pos="center")
    s.view(-0.4, 5.4, -0.7, 5.2)
    for box in SL:
        s.region(rect(box), color="muted", edge="ink")
    for box in SH:
        s.region(rect(box), color="accent", edge="accent")
    s.segment((C + D, -0.3), (C + D, 5.1), dash="dashed")
    s.label((C + D, -0.3), "x = c + d", pos="below")
    s.label((1.1, 0.35), "A^- + B^-", pos="center", halo=True)
    s.label((3.75, 1.0), "A^+ + B^+", pos="center", halo=True)
