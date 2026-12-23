"""G9, Chapter 7, fig:hndl-link. A chain of three trivial knots with framings, and the linking matrix.

The knots are circles of the radius 1 around 0, 1.45 and 2.9. At the upper crossing of two neighbours the right one is above, and at
the lower crossing the left one. All three are directed counterclockwise or clockwise as in TURN. The program computes the
linking numbers as half of the sum of the signs of the crossings and compares them with the matrix.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

STEP, FRAMES = 1.45, (3, 2, 2)
TURN = (1, -1, 1)
C = [np.array([STEP * i, 0.0]) for i in range(3)]
COLOURS = ("series1", "series2", "series3")
UP = math.degrees(math.acos(STEP / 2))                         # the angle of the upper crossing on the left circle


def direction(i, deg):
    a = math.radians(deg)
    return TURN[i] * np.array([-math.sin(a), math.cos(a)])


def linking(i):
    """The linking number of the knots i and i + 1."""
    total = 0
    for left, right, over_left in ((UP, 180 - UP, False), (-UP, 180 + UP, True)):
        a, b = direction(i, left), direction(i + 1, right)
        over, under = (a, b) if over_left else (b, a)
        total += int(np.sign(over[0] * under[1] - over[1] * under[0]))      # right handed: under is left of over
    assert total % 2 == 0
    return total // 2


Q = [[FRAMES[0], linking(0), 0], [linking(0), FRAMES[1], linking(1)], [0, linking(1), FRAMES[2]]]
assert Q == [[3, 1, 0], [1, 2, 1], [0, 1, 2]] and round(np.linalg.det(np.array(Q, float))) == 7

ALT = ("Three round knots in a row like the links of a chain, with the numbers 3, 2 and 2 beside them. The neighbours are linked. "
       "Beside the chain is the matrix with the rows 3, 1, 0 and 1, 2, 1 and 0, 1, 2.")


@figure("g9-hndl-link", size=(FULL * 0.98, 1.75), alt=ALT)
def link(ax):
    ax.view(-1.35, 7.4, -1.25, 1.65)
    gap = 7.0
    for i in range(3):
        cut = []                                               # the places where this knot passes below
        if i < 2:
            cut.append(UP)
        if i > 0:
            cut.append(180 + UP)
        cut = sorted(x % 360 for x in cut)
        for a, b in zip(cut, cut[1:] + [cut[0] + 360]):
            ax.arc(C[i], 1, a + gap, b - gap, color=COLOURS[i], width=1.6)
        mid = 270 + (12 if TURN[i] > 0 else -12)
        t = np.radians([mid - 5 * TURN[i], mid])
        ax.path([C[i] + (math.cos(x), math.sin(x)) for x in t], color=COLOURS[i], width=1.6, arrow="->")
        ax.label(C[i] + (0, 1), str(FRAMES[i]), pos="above", color=COLOURS[i], gap=4)
        ax.label(C[i] + ((-0.55, 0) if i == 0 else (0, 0) if i == 1 else (0.55, 0)), f"K_{i + 1}", pos="center", color=COLOURS[i])
    rows = r" \\ ".join(" & ".join(str(x) for x in r) for r in Q)
    ax.label((5.85, 0), rf"Q_L = \begin{{pmatrix}} {rows} \end{{pmatrix}}", pos="center", box=(3.4, 1.4))
