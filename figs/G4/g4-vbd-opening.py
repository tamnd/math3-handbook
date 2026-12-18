"""G4, Chapter 6, fig:vbd-opening.

Two panels. (a) The cylinder S^1 x R drawn as the lines {p} x [-1.4, 1.4] over the circle of radius 2, with the zero
section (the circle) and the section at height 1. (b) The Möbius band x(t, s) = ((2 + s cos(t/2)) cos t,
(2 + s cos(t/2)) sin t, s sin(t/2)) for s in [-1, 1], in which the line over the point of angle t has turned by t/2,
with the zero section and the section t -> x(t, 0.8 cos(t/2)). The band is drawn turned by 2 pi / 3 about the
vertical axis, so that the point x(pi, 0), where the section meets the zero section, faces the reader.

The program checks that x(t + 2 pi, s) = x(t, -s), so that the section of (b) closes up because cos(t/2) changes
sign over one turn, and that this section meets the zero section at t = pi and nowhere else on the grid.
"""

import math

import numpy as np

from g4kit import Scene, grid, rotation
from mhb.figlib import FULL, figure


def cyl(t, s):
    return np.array([2 * math.cos(t), 2 * math.sin(t), s])


def mob(t, s):
    r = 2 + s * math.cos(t / 2)
    return np.array([r * math.cos(t), r * math.sin(t), s * math.sin(t / 2)])


TURN = rotation((0, 0, 1), 2 * math.pi / 3)


def shown(p):
    """The band turned by 2 pi / 3 about the vertical axis, so that the zero of the section faces the reader."""
    return TURN @ p


for t in np.linspace(0, 2 * math.pi, 13):
    for s in (-1, -0.3, 0.6):
        assert np.allclose(mob(t + 2 * math.pi, s), mob(t, -s))
TS = np.linspace(0, 2 * math.pi, 241)
SEC = [shown(mob(t, 0.8 * math.cos(t / 2))) for t in TS]
assert np.allclose(SEC[0], SEC[-1])
ZEROS = [t for t in TS if abs(math.cos(t / 2)) < 1e-9]
assert len(ZEROS) == 1 and abs(ZEROS[0] - math.pi) < 1e-9
C = grid(cyl, 0, 2 * math.pi, -1.4, 1.4, 48, 4)
M = grid(lambda t, s: shown(mob(t, s)), 0, 2 * math.pi, -1, 1, 72, 6)
ALT = ("Two panels. On the left, an upright cylinder made of vertical lines around a circle, with the circle drawn "
       "in the middle and a second circle drawn one unit above it. On the right, a twisted band made of lines "
       "around a circle, with the circle in the middle and a curve on the band that crosses the circle once.")


@figure("g4-vbd-opening", size=(FULL, 2.3), panels=2, view=(-60, 26), share=False, alt=ALT)
def opening(a, b):
    s = Scene(a)
    s.surface(C, color="series4", edge="series4", width=0.05, k=(0.4, 0.9), opacity=0.85)
    for t in np.linspace(0, 2 * math.pi, 24, endpoint=False):
        s.curve([cyl(t, -1.4), cyl(t, 1.4)], color="series4", width=0.35)
    s.curve([cyl(t, 0) for t in TS], color="ink", width=0.9, bias=0.3)
    s.curve([cyl(t, 1) for t in TS], color="series1", width=1.1, bias=0.3)
    s.draw()
    a.label(cyl(-0.6, -1.4), "S^1 \\times \\mathbb{R}", pos="below")
    s = Scene(b)
    s.surface(M, color="series3", edge="series3", width=0.05, k=(0.4, 0.9), opacity=0.85)
    for t in np.linspace(0, 2 * math.pi, 24, endpoint=False):
        s.curve([shown(mob(t, -1)), shown(mob(t, 1))], color="series3", width=0.35)
    s.curve([shown(mob(t, 0)) for t in TS], color="ink", width=0.9, bias=0.2)
    s.curve(SEC, color="series1", width=1.1, bias=0.25)
    s.draw()
    s = Scene(b)
    s.dot(shown(mob(math.pi, 0)), r=0.07, color="series2")
    s.draw()
    b.label(np.array([0, 0, -1.0]) + 2 * np.array([0.5, -0.87, 0]), "E_1", pos="below")
