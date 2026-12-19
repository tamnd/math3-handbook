"""N6, Chapter 13, fig:haus-sierpinski. The Sierpinski triangle as a union of three half-size copies.

The maps are f_1(x) = x/2, f_2(x) = x/2 + (1/2, 0) and f_3(x) = x/2 + (1/4, sqrt(3)/4), similarities of ratio 1/2
toward the corners of the triangle T with corners (0, 0), (1, 0) and (1/2, sqrt(3)/2). Left: T and the three images
f_i(T), in three tints; they meet only at corners, and the open triangle inside T is a set V for the open set
condition. Right: the stage 5 approximation, the union of the 3^5 = 243 images of T under the words of length 5,
each a triangle of side 2^(-5).

The program checks that the three images of the open triangle lie in T and do not overlap (on a grid of 150 x 150
points none lies inside two of them), the count of 243 triangles, and that the total area (3/4)^5 times the area of
T is the sum of their areas.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

H = math.sqrt(3) / 2
T = [(0.0, 0.0), (1.0, 0.0), (0.5, H)]
SHIFTS = [(0.0, 0.0), (0.5, 0.0), (0.25, H / 2)]


def image(word, pts):
    for i in reversed(word):
        pts = [(x / 2 + SHIFTS[i][0], y / 2 + SHIFTS[i][1]) for x, y in pts]
    return pts


def inside(p, tri):
    (x1, y1), (x2, y2), (x3, y3) = tri
    d = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
    a = ((y2 - y3) * (p[0] - x3) + (x3 - x2) * (p[1] - y3)) / d
    b = ((y3 - y1) * (p[0] - x3) + (x1 - x3) * (p[1] - y3)) / d
    return a > 1e-12 and b > 1e-12 and 1 - a - b > 1e-12


FIRST = [image((i,), T) for i in range(3)]
for i in range(150):
    for j in range(150):
        p = ((i + 0.5) / 150, (j + 0.5) / 150 * H)
        assert sum(inside(p, tri) for tri in FIRST) <= 1
        if any(inside(p, tri) for tri in FIRST):
            assert inside(p, T)
STAGE = [image(w, T) for w in itertools.product(range(3), repeat=5)]
assert len(STAGE) == 243


def area(t):
    (x1, y1), (x2, y2), (x3, y3) = t
    return abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) / 2


assert abs(sum(map(area, STAGE)) - 0.75 ** 5 * area(T)) < 1e-12

ALT = ("Two panels. Left: a large outlined triangle with three half-size triangles inside it in three tints, at "
       "its three corners, leaving the middle triangle white. Right: the fifth stage of the Sierpinski triangle,"
       " 243 small filled triangles.")


@figure("n6-haus-sierpinski", size=(FULL, 2.0), panels=2, alt=ALT)
def sierpinski(a, b):
    for i, tri in enumerate(FIRST):
        a.region(tri, color=f"series{i + 1}", k=0.6, edge="ink")
        cx, cy = sum(p[0] for p in tri) / 3, sum(p[1] for p in tri) / 3
        a.label((cx, cy), rf"f_{i + 1}(T)", pos="center", size="footnotesize")
    a.polygon(T, color="ink", width=0.8)
    a.caption = r"$T$ and its three images"
    for tri in STAGE:
        b.path(tri, color=None, closed=True, fill=tint("ink", 0.15))
    b.polygon(T, color="muted", width=0.4)
    b.caption = r"the union of the $243$ images of $T$ at stage $5$"
