"""N3, Chapter 2, fig:mtop-equivalent-balls.

The balls of radius 1 about the origin for d_1 (a diamond), d_2 (a disc) and d_inf (a square), nested in this
order, and the d_inf ball of radius 1/2 (a small square) inside the d_1 ball of radius 1.

The method: the program checks the nesting on the drawn boundaries, and that the small square lies in the diamond,
since d_1 <= 2 d_inf.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIAMOND = [(1, 0), (0, 1), (-1, 0), (0, -1)]
SQUARE = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
SMALL = [(0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5), (0.5, -0.5)]
CIRCLE = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
assert all(abs(x) + abs(y) <= 1 for x, y in SMALL)
for x, y in CIRCLE:
    assert max(abs(x), abs(y)) <= 1 + 1e-12 and abs(x) + abs(y) >= 1 - 1e-12
ALT = ("Around the origin: a square with corners at (1, 1), (-1, 1), (-1, -1) and (1, -1), labelled d_infinity; a "
       "dashed circle of radius 1, labelled d_2; a dotted square standing on its corner with corners on the axes, "
       "labelled d_1; and a small shaded square with corners at (1/2, 1/2) and so on, inside the corner square.")


@figure("n3-mtop-equivalent-balls", size=(FULL, 2.2), alt=ALT)
def balls(c):
    c.view(-1.35, 1.35, -1.25, 1.25)
    c.path(SQUARE, color="series1", width=1.0, closed=True)
    c.path(CIRCLE, color="series2", width=1.0, dash="dashed", closed=True)
    c.path(DIAMOND, color="series3", width=1.0, dash="dotted", closed=True)
    c.region(SMALL, color="muted", k=0.8)
    c.path(SMALL, color="ink", width=0.6, closed=True)
    c.label((1, -1), r"d_\infty", pos="below right", color="series1")
    c.label((math.cos(-0.9), math.sin(-0.9)), r"d_2", pos="below right", color="series2")
    c.label((-0.5, 0.5), r"d_1", pos="above left", color="series3")
    c.label((0.5, 0.5), r"\tfrac12", pos="above right", size="footnotesize")
    c.point((0, 0), color="ink", r=1.2)
