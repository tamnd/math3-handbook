"""G8, Chapter 11, fig:rsym-flats.

Symmetric 3 x 3 matrices with trace 0 and with the entries (1, 3) and (2, 3) equal to 0, with the orthonormal basis
diag(1, -1, 0)/sqrt 2, diag(1, 1, -2)/sqrt 6 and S. The discs of radius 1 in two planes: the diagonal matrices a, and their conjugates
under the rotation k by 30 degrees in the first two coordinates. The thick lines are the matrices with two equal eigenvalues.

The program checks the coordinates of the conjugates, the angle 60 degrees, and the equal eigenvalues.
"""

import math

import numpy as np

from g8rsymkit import rot
from mhb.figlib import FULL, figure
from rmetkit import Scene, grid

U = np.diag([1.0, -1.0, 0.0]) / math.sqrt(2)
D = np.diag([1.0, 1.0, -2.0]) / math.sqrt(6)
S = np.zeros((3, 3))
S[0, 1] = S[1, 0] = 1 / math.sqrt(2)
K = np.eye(3)
K[:2, :2] = rot(30)


def coords(V):
    """The coordinates (U, S, D), so that the common line of the planes is vertical."""
    c = np.array([np.trace(V @ E) for E in (U, S, D)])
    assert abs(sum(x * E for x, E in zip(c, (U, S, D))) - V).max() < 1e-12
    return c


def pt(r, t, turned):
    V = r * (math.sin(t) * U + math.cos(t) * D)
    return coords(K @ V @ K.T if turned else V)


assert abs(pt(1, math.pi / 2, False) @ pt(1, math.pi / 2, True) - 0.5) < 1e-12
assert abs(pt(1, 0, True) - np.array([0, 0, 1])).max() < 1e-12
WALLS = [0, math.pi / 3, 2 * math.pi / 3]
for t in WALLS:
    e = np.sort(np.linalg.eigvalsh(math.sin(t) * U + math.cos(t) * D))
    assert min(e[1] - e[0], e[2] - e[1]) < 1e-12
ALT = ("Two round discs that cross in a vertical line, like two pages of a book. On each disc three thick lines through the "
       "middle cut it into six equal sectors. One of the lines is common.")


@figure("g8-rsym-flats", size=(0.7 * FULL, 2.7), view=(-62, 24), alt=ALT)
def picture(ax):
    s = Scene(ax)
    for turned, col in ((False, "series1"), (True, "series2")):
        s.surface(grid(lambda r, t, f=turned: pt(r, t, f), 0, 1, 0, 2 * math.pi, 10, 60), color=col, edge=col, width=0.05,
                  k=(0.6, 0.85), opacity=0.9)
        for t in WALLS:
            s.curve([pt(r, t, turned) for r in np.linspace(-1, 1, 41)], bias=0.02, color="ink", width=1.6)
    s.draw()
    ax.label(pt(1, math.pi / 2, False), r"\mathfrak{a}", pos="right", gap=4, color="series1")
    ax.label(pt(1, math.pi / 2, True), r"\mathrm{Ad}(k)\mathfrak{a}", pos="right", gap=4, color="series2")
    ax.label((0, 0, 1), r"\frac{1}{\sqrt{6}}\,\mathrm{diag}(1, 1, -2)", pos="above", gap=4, size="footnotesize")
