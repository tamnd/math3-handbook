"""N5, Chapter 3, fig:cint-goursat.

Four steps of the subdivision of the proof of Goursat's theorem, for the triangle T with the vertices 0, 4 and
1 + 3i. Each step cuts the kept triangle into four by the midpoints of its sides and keeps one of them. The perimeter
of T is 4 + sqrt(10) + sqrt(18), about 11.405, and the perimeter of T_4 is 1/16 of it.

The method: the program performs the subdivision with a fixed choice of the kept part, checks that each kept
triangle lies in the one before, and checks the perimeters.
"""

import math

from mhb.figlib import FULL, figure

T0 = [(0.0, 0.0), (4.0, 0.0), (1.0, 3.0)]


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def quarters(t):
    a, b, c = t
    ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
    return [[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]]


def perimeter(t):
    return sum(math.dist(t[i], t[(i + 1) % 3]) for i in range(3))


def inside(p, t):
    (x1, y1), (x2, y2), (x3, y3) = t
    d = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
    l1 = ((y2 - y3) * (p[0] - x3) + (x3 - x2) * (p[1] - y3)) / d
    l2 = ((y3 - y1) * (p[0] - x3) + (x1 - x3) * (p[1] - y3)) / d
    return min(l1, l2, 1 - l1 - l2) > -1e-12


CHOICE = [1, 3, 0, 2]
KEPT = [T0]
for j in CHOICE:
    KEPT.append(quarters(KEPT[-1])[j])
for k in range(1, 5):
    assert all(inside(p, KEPT[k - 1]) for p in KEPT[k])
    assert abs(perimeter(KEPT[k]) - perimeter(T0) / 2 ** k) < 1e-12
assert abs(perimeter(T0) - (4 + math.sqrt(10) + math.sqrt(18))) < 1e-12 and abs(perimeter(T0) - 11.405) < 1e-3
ALT = ("A triangle with the vertices 0, 4 and 1 + 3i, cut into four by the segments between the midpoints of its "
       "sides. One of the four parts, T_1, is shaded and cut again, and so on four times. The kept triangles T_1 to "
       "T_4 are shaded darker and darker and shrink towards a point in the lower right part of T.")


@figure("n5-cint-goursat", size=(FULL * 0.62, 2.0), aspect="equal", alt=ALT)
def goursat(c):
    ks = [0.85, 0.7, 0.55, 0.4]
    for k in range(1, 5):
        c.region(KEPT[k], color="accent", k=ks[k - 1])
    for k in range(4):
        for q in quarters(KEPT[k]):
            c.polygon(q, color="muted" if k else "ink", width=0.4 if k else 0.8)
    c.polygon(T0, color="ink", width=0.8)
    c.point((0, 0), "0", pos="below")
    c.point((4, 0), "4", pos="below")
    c.point((1, 3), "1 + 3i", pos="above")
    # T_2 is the middle quarter of T_1, so the two have the same centroid. Each label sits at the centroid of a
    # quarter that nothing else is drawn in: the top quarter of T and of T_1, and T_2 itself.
    for k, t in ((0, quarters(T0)[2]), (1, quarters(KEPT[1])[2]), (2, KEPT[2])):
        cx = sum(p[0] for p in t) / 3
        cy = sum(p[1] for p in t) / 3
        if k:
            c.label((cx, cy), f"T_{k}", pos="center", size="footnotesize")
        else:
            c.label((cx, cy), "T", pos="center")
