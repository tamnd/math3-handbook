"""G26, Chapter 8, fig:isym-steiner. Two Steiner steps that take a triangle to a rhombus.

T has the corners (0, 0), (2, 0) and (0, 1). The first step in the direction e2 moves each vertical chord so that
its midpoint lies on the horizontal axis, and gives the triangle with the corners (0, -1/2), (2, 0) and (0, 1/2).
The second step in the direction e1 gives the rhombus with the corners (-1, 0), (0, -1/2), (1, 0) and (0, 1/2).
The program checks the areas 1 and the perimeters 3 + sqrt 5, 1 + sqrt 17 and 2 sqrt 5 of the table.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def perimeter(p):
    return sum(math.dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))


def area(p):
    return 0.5 * sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))


T = [(0.0, 0.0), (2.0, 0.0), (0.0, 1.0)]
T1 = [(0.0, -0.5), (2.0, 0.0), (0.0, 0.5)]
T2 = [(-1.0, 0.0), (0.0, -0.5), (1.0, 0.0), (0.0, 0.5)]
assert np.allclose([area(p) for p in (T, T1, T2)], 1.0)
assert np.allclose([perimeter(p) for p in (T, T1, T2)], [3 + math.sqrt(5), 1 + math.sqrt(17), 2 * math.sqrt(5)])

XS = [0.25 * k for k in range(1, 8)]
CH0 = [((x, 0.0), (x, 1 - x / 2)) for x in XS]
CH1 = [((x, -(1 - x / 2) / 2), (x, (1 - x / 2) / 2)) for x in XS]
YS = [0.1 * k for k in range(-4, 5)]
CH2 = [((-(1 - 2 * abs(y)), y), (1 - 2 * abs(y), y)) for y in YS]
for (p, q), (r, s) in zip(CH0, CH1):
    assert np.isclose(q[1] - p[1], s[1] - r[1]) and np.isclose(r[1] + s[1], 0.0)

ALT = ("Three panels. Left: a right triangle with corners at the origin, at (2, 0) and at (0, 1), crossed by vertical "
       "chords. Middle: the same chords, each moved up or down so that its midpoint lies on the horizontal axis; "
       "together they fill a triangle with corners (0, -1/2), (0, 1/2) and (2, 0). Right: a rhombus with corners "
       "(-1, 0), (1, 0), (0, -1/2) and (0, 1/2), crossed by horizontal chords centred on the vertical axis.")


@figure("g26-isym-steiner", size=(FULL, 1.45), panels=3, share=True, ratios=(1.0, 1.0, 1.0), alt=ALT)
def steiner(a, b, c):
    for ax, P, ch, name, x in ((a, T, CH0, "T", 1.0), (b, T1, CH1, r"\operatorname{St}_{e_2} T", 1.0),
                               (c, T2, CH2, r"\operatorname{St}_{e_1} \operatorname{St}_{e_2} T", 0.0)):
        ax.view(-1.1, 2.1, -0.95, 1.1)
        ax.line((-1.1, 0.0), (2.1, 0.0))
        ax.region(P, color="accent", k=0.35, edge="ink")
        for p, q in ch:
            ax.segment(p, q, color="accent", width=0.6)
        ax.label((x, -0.8), name, pos="center", size="footnotesize")
