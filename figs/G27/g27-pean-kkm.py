"""G27, Chapter 1, fig:pean-kkm. The KKM sets C_i = {x : x_i >= 1/3} in the triangle Delta^2.

The triangle is drawn with e_0, e_1, e_2 at the corners of an equilateral triangle, a point x with barycentric
coordinates (x_0, x_1, x_2) at x_0 e_0 + x_1 e_1 + x_2 e_2. The part of C_i in no other set is a rhombus with corner e_i,
in the tint of colour i; the part in two sets C_i, C_j is a small triangle, in a grey tint. The program checks on a
grid of points that each point lies in C_i for some i in its carrier, that the rhombi and small triangles cover the
triangle, and that the only grid point in all three sets is the centre (1/3, 1/3, 1/3).
"""

import itertools
import math
from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure

E = [np.array((0.0, 0.0)), np.array((1.0, 0.0)), np.array((0.5, math.sqrt(3) / 2))]


def pt(x):
    return sum(float(x[i]) * E[i] for i in range(3))


def bary(i, j, s):
    """The point of the edge e_i e_j with x_j = s."""
    x = [Fr(0)] * 3
    x[i], x[j] = 1 - s, s
    return x


T = Fr(1, 3)
CEN = [T, T, T]
KITES = []
for i in range(3):
    j, k = (i + 1) % 3, (i + 2) % 3
    e = [Fr(0)] * 3
    e[i] = Fr(1)
    KITES.append([e, bary(i, j, T), CEN, bary(i, k, T)])
PAIRS = [[bary(i, (i + 1) % 3, T), bary(i, (i + 1) % 3, 2 * T), CEN] for i in range(3)]

N = 30
grid = [(Fr(a, N), Fr(b, N), Fr(N - a - b, N)) for a in range(N + 1) for b in range(N + 1 - a)]
for x in grid:
    carrier = {i for i in range(3) if x[i] > 0}
    assert any(x[i] >= T for i in carrier)
assert [x for x in grid if all(x[i] >= T for i in range(3))] == [(T, T, T)]


def area(poly):
    p = [pt(x) for x in poly]
    return 0.5 * abs(sum(p[m][0] * p[m - 1][1] - p[m - 1][0] * p[m][1] for m in range(len(p))))


assert abs(sum(area(q) for q in KITES + PAIRS) - area([[1, 0, 0], [0, 1, 0], [0, 0, 1]])) < 1e-12

ALT = ("A triangle with corners e 0, e 1, e 2. Near each corner a coloured four sided region marked C 0, C 1 or C 2. "
       "Between two of them along each side a small grey triangle where two sets overlap. The three sets meet only at "
       "the centre, which is marked by a dot.")

NAMES = ["e_0", "e_1", "e_2"]
POS = ["below left", "below right", "above"]


@figure("g27-pean-kkm", size=(FULL * 0.55, 2.2), alt=ALT)
def plot(a):
    for i, q in enumerate(KITES):
        a.region([pt(x) for x in q], color=f"series{i + 1}", k=0.75)
    for q in PAIRS:
        a.region([pt(x) for x in q], color="muted", k=0.55)
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        a.segment(pt(bary(i, j, 2 * T)), pt(bary(i, k, 2 * T)), color=f"series{i + 1}", width=1.0)
    a.polygon(E, color="ink", width=0.8)
    for i in range(3):
        a.point(E[i], NAMES[i], pos=POS[i], r=1.6, size="footnotesize")
        a.label(0.62 * E[i] + 0.38 * pt(CEN), f"C_{i}", pos="center", size="footnotesize")
    a.point(pt(CEN), r=1.8)
    a.view(-0.15, 1.15, -0.12, 0.98)
