"""N20, Chapter 3, fig:arco-graph. The graph of (2 + x^2 - y^2)/4 over the unit square and the tangent parallelograms of 16 cells.

The parallelogram over a cell with the center c has the area sqrt(1 + |Du(c)|^2) times the area of the cell. The program adds
these areas and compares the sum with the integral, which it computes on a fine grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 4
CENTERS = [((2 * i + 1) / (2 * N), (2 * j + 1) / (2 * N)) for i in range(N) for j in range(N)]


def u(x, y):
    return (2 + x * x - y * y) / 4


def flat(c, x, y):
    """The point of the tangent plane of the graph at the center c."""
    return (x, y, u(*c) + c[0] / 2 * (x - c[0]) - c[1] / 2 * (y - c[1]))


def total(n):
    s = (np.arange(n) + 0.5) / n
    x, y = np.meshgrid(s, s)
    return float(np.mean(np.sqrt(1 + (x * x + y * y) / 4)))


e = 1 / (2 * N)
parts = 0.0
for c in CENTERS:
    p, q, r = (np.array(flat(c, c[0] + s * e, c[1] + t * e)) for s, t in ((-1, -1), (1, -1), (-1, 1)))
    parts += np.linalg.norm(np.cross(q - p, r - p))
assert math.isclose(parts, total(N)) and abs(parts - 1.0779) < 5e-5 and abs(total(1000) - 1.0790) < 5e-5
ALT = ("A saddle surface over the unit square, which is drawn with dashed lines on the floor. The surface rises along the first "
       "axis and falls along the second. Curves lie over the lines of a grid of 16 cells, and a flat shaded tile touches the "
       "surface over the center of each cell.")


@figure("n20-arco-graph", size=(FULL * 0.75, 2.6), view=(-60, 24), alt=ALT)
def draw(one):
    for i, c in enumerate(CENTERS):
        one.polygon3([flat(c, c[0] + s * e, c[1] + t * e) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                     fill="accent", k=0.8 if (i // N + i) % 2 else 0.6, opacity=1.0, edge=None)
        one.point(flat(c, *c), r=1.0)
    s = np.linspace(0, 1, 25)
    for k in range(N + 1):
        one.path([(k / N, t, u(k / N, t)) for t in s], color="ink", width=0.7)
        one.path([(t, k / N, u(t, k / N)) for t in s], color="ink", width=0.7)
    for p, q in (((0, 0), (1, 0)), ((1, 0), (1, 1))):
        one.path([(*p, 0), (*q, 0)], color="muted", width=0.5, dash="dashed")
    for p in ((0, 0), (1, 0), (1, 1)):
        one.path([(*p, 0), (*p, u(*p))], color="muted", width=0.5, dash="dashed")
    one.label((0.5, 0, 0), "x", pos="below left", size="footnotesize", gap=3)
    one.label((1, 0.5, 0), "y", pos="below right", size="footnotesize", gap=3)
