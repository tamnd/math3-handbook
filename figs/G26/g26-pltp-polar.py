"""G26, Chapter 3, fig:pltp-polar. An octagon and its polar, with a vertex and an edge that correspond.

The octagon P is [-1, 1]^2 cut by |x1| + |x2| <= 3/2. Its rows are <a, x> <= 1 for the eight vectors a in A below,
so its polar is conv A. The program finds the vertices of P, checks that each one has exactly two vectors a with
<a, v> = 1, and checks the pairs that the figure marks: the vertex (1, 1/2) of P and the edge from (1, 0) to
(2/3, 2/3) of the polar, and the edge x1 = 1 of P and the vertex (1, 0) of the polar.
"""

import math
from fractions import Fraction as Fr
from itertools import combinations

from mhb.figlib import FULL, figure

H = Fr(1, 2)
T = Fr(2, 3)
A = [(1, 0), (T, T), (0, 1), (-T, T), (-1, 0), (-T, -T), (0, -1), (T, -T)]


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


def vertices(rows):
    out = []
    for a, b in combinations(rows, 2):
        det = a[0] * b[1] - a[1] * b[0]
        if det == 0:
            continue
        x = (Fr(b[1] - a[1]) / det, Fr(a[0] - b[0]) / det)
        if all(dot(r, x) <= 1 for r in rows) and x not in out:
            out.append(x)
    return out


VP = vertices(A)
assert set(VP) == {(s * 1, t * H) for s in (1, -1) for t in (1, -1)} | {(s * H, t * 1) for s in (1, -1) for t in (1, -1)}
for v in VP:
    assert sum(1 for a in A if dot(a, v) == 1) == 2
V = (Fr(1), H)
assert [a for a in A if dot(a, V) == 1] == [(1, 0), (T, T)]
assert {v for v in VP if v[0] == 1} == {(1, H), (1, -H)}
assert [a for a in A if dot(a, (1, H)) == 1 and dot(a, (1, -H)) == 1] == [(1, 0)]

ANG = sorted(VP, key=lambda p: math.atan2(p[1], p[0]))
OCT = [(float(x), float(y)) for x, y in ANG]
POL = [(float(x), float(y)) for x, y in A]

ALT = ("Two panels. Left: a shaded octagon with the corners (1, 1/2), (1/2, 1) and their images under the symmetries "
       "of the square; the corner (1, 1/2) and the vertical edge on the line x = 1 are drawn thick. Right: its polar, "
       "a shaded octagon with the corners (1, 0), (2/3, 2/3), (0, 1) and their images; the edge from (1, 0) to "
       "(2/3, 2/3) and the corner (1, 0) are drawn thick.")


@figure("g26-pltp-polar", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def polar(left, right):
    left.view(-1.5, 1.6, -1.25, 1.25)
    left.region(OCT, color="accent", edge="accent")
    left.segment((1, -0.5), (1, 0.5), color="ink", width=1.6)
    left.point((1, 0.5), r=1.8)
    left.label((1, 0.5), "v", pos="right")
    left.label((1, -0.1), "F", pos="right")
    left.label((-0.45, 0.4), "P", pos="center")
    left.point((0, 0), r=0.8)
    left.label((0, 0), "0", pos="below")
    right.view(-1.5, 1.6, -1.25, 1.25)
    right.region(POL, color="accent", edge="accent")
    right.segment((1, 0), (2 / 3, 2 / 3), color="ink", width=1.6)
    right.point((1, 0), r=1.8)
    right.label((1, 0), "\\widehat{F}", pos="right")
    right.label((0.84, 0.36), "\\widehat{v}", pos="above right")
    right.label((-0.4, 0.3), "P^\\circ", pos="center")
    right.point((0, 0), r=0.8)
    right.label((0, 0), "0", pos="below")
