"""G4, Chapter 11, fig:frb-reeb.

The Reeb foliation of the solid cylinder r <= 1, the kernel of (1 - r^2)^2 dz - 2(x dx + y dy). (a) The section
y = 0: the curves z = 1/(1 - x^2) + c for c = -1, -0.5, ..., 4.5, cut off at z = 6, and the two lines x = +-1 of
the wall. (b) The leaves with c = 0 and c = 1.5 as surfaces, cut in half by the vertical plane across the line of sight, cut off at z = 6, inside the wall drawn as a grid.
Both panels draw z at the scale 0.35.

The program checks that the curves of (a) are killed by the form: along z = 1/(1 - x^2) + c the slope is
2x/(1 - x^2)^2, so (1 - x^2)^2 dz/dx - 2x = 0, tested by central differences. It also checks that the leaves of
(b) reach the height 6 at the radius sqrt(1 - 1/(6 - c)).
"""

import math

import numpy as np

from g4kit import Scene
from mhb.figlib import FULL, figure

TOP = 6.0
Z = 0.35
CS = [-1 + 0.5 * k for k in range(12)]
H = 1e-6


def leaf(x, c):
    return 1 / (1 - x * x) + c


for c in CS:
    for x in np.linspace(-0.95, 0.95, 39):
        dz = (leaf(x + H, c) - leaf(x - H, c)) / (2 * H)
        assert abs((1 - x * x) ** 2 * dz - 2 * x) < 1e-6


def rmax(c):
    return math.sqrt(1 - 1 / (TOP - c))


for c in (0.0, 1.5):
    assert abs(leaf(rmax(c), c) - TOP) < 1e-12


def cup(c, nr=8, nt=36):
    rs = np.linspace(0, rmax(c), nr + 1)
    ts = np.linspace(0, 2 * math.pi, nt + 1)
    return np.array([[[r * math.cos(t), r * math.sin(t), Z * leaf(r, c)] for t in ts] for r in rs])


WALL = np.array([[[math.cos(t), math.sin(t), Z * z] for z in np.linspace(0, TOP, 7)]
                 for t in np.linspace(0, 2 * math.pi, 37)])
ALT = ("Two panels. On the left, a strip between two vertical lines filled with U-shaped curves, one above the "
       "other, each climbing steeply up toward both lines. On the right, a transparent cylinder holding two "
       "nested cup-shaped surfaces whose rims climb toward the cylinder wall.")


@figure("g4-frb-reeb", size=(FULL, 2.6), panels=2, view=(-55, 18), share=False, alt=ALT)
def reeb(a, b):
    a.view(-1.6, 1.6, -0.3, Z * TOP + 0.1)
    for side in (-1, 1):
        a.path([(side, 0), (side, Z * TOP)], color="series2", width=1.2)
    for c in CS:
        x1 = math.sqrt(1 - 1 / (TOP - c))
        xs = np.linspace(-x1, x1, 121)
        a.path([(x, Z * leaf(x, c)) for x in xs], color="series1", width=0.7)
    a.path([(-1.4, 0), (1.4, 0)], color="muted", width=0.4)
    a.label((1, 0), "x = 1", pos="below", color="series2", size="scriptsize")
    a.label((-1, 0), "x = -1", pos="below", color="series2", size="scriptsize")
    s = Scene(b)
    s.surface(WALL, color="series2", edge="series2", width=0.15, k=(0.85, 0.95), opacity=0.35)
    eye = s.cam.eye
    for c, col in ((0.0, "series1"), (1.5, "series3")):
        P = cup(c)
        s.surface(P, color=col, edge=col, width=0.08, k=(0.5, 0.8),
                  skip=lambda i, j, P=P: (P[i, j] + P[i + 1, j + 1])[:2] @ eye[:2] > 0)
    s.draw()
