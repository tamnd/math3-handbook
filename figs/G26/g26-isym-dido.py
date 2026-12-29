"""G26, Chapter 8, fig:isym-dido. Four closed curves of length 1 and the areas inside them.

The program builds a rectangle with the sides 0.4 and 0.1, a square, a regular hexagon and a circle, all of
perimeter 1, and checks the areas 0.0400, 0.0625, 0.0722 and 0.0796 of the caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def perimeter(p):
    return sum(math.dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))


def area(p):
    return 0.5 * sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))


RECT = [(-0.2, -0.05), (0.2, -0.05), (0.2, 0.05), (-0.2, 0.05)]
SQUARE = [(-0.125, -0.125), (0.125, -0.125), (0.125, 0.125), (-0.125, 0.125)]
HEX = [(math.cos(k * math.pi / 3) / 6, math.sin(k * math.pi / 3) / 6) for k in range(6)]
RAD = 1 / (2 * math.pi)
CIRC = [(RAD * math.cos(2 * math.pi * k / 720), RAD * math.sin(2 * math.pi * k / 720)) for k in range(720)]

SHAPES = [RECT, SQUARE, HEX, CIRC]
assert np.allclose([perimeter(s) for s in SHAPES[:3]], 1.0)
assert np.allclose(2 * math.pi * RAD, 1.0)
AREAS = [area(s) for s in SHAPES[:3]] + [math.pi * RAD ** 2]
assert np.allclose(AREAS, [0.04, 0.0625, 1 / (8 * math.sqrt(3)), 1 / (4 * math.pi)])
TEXT = ["%.4f" % a for a in AREAS]
assert TEXT == ["0.0400", "0.0625", "0.0722", "0.0796"]

ALT = ("Four shapes in a row, each bounded by a curve of length 1: a long thin rectangle, a square, a regular hexagon "
       "and a circle. Under each shape is the area inside it: 0.0400, 0.0625, 0.0722 and 0.0796. The circle is the "
       "largest.")


@figure("g26-isym-dido", size=(FULL, 1.35), panels=4, share=True, alt=ALT)
def dido(a, b, c, d):
    for ax, s, t in zip((a, b, c, d), SHAPES, TEXT):
        ax.view(-0.23, 0.23, -0.27, 0.18)
        ax.region(s, color="accent", k=0.45, edge="ink")
        ax.label((0.0, -0.215), t, pos="center", size="footnotesize")
