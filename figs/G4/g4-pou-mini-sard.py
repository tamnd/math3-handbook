"""G4, Chapter 4, fig:pou-mini-sard.

Two panels with the closed curve c(t) = (1 + 0.3 cos 3t)(cos t, sin t), t in [0, 2 pi], a smooth image of S^1 in
the plane. (a) The closed squares of the grid of side 1/4 that meet the curve. (b) The squares of side 1/16. Under
each panel is printed the number of squares and their total area.

The squares are found by sampling the curve at 20000 points, whose spacing is less than 1/200, and by taking the
cells of the grid that contain a sample or lie next to a cell that does and meet the curve between two samples. The
program checks that the total area drops by a factor between 3 and 5 when the side drops by the factor 4, and that it
is within 10 percent of (4/pi) L s for the length L of the curve and the side s: a segment of length l in the
direction theta meets about l (|cos theta| + |sin theta|)/s squares, and 4/pi is the mean of |cos| + |sin|.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 20001)
R = 1 + 0.3 * np.cos(3 * T)
X, Y = R * np.cos(T), R * np.sin(T)
LENGTH = float(np.sum(np.hypot(np.diff(X), np.diff(Y))))
assert float(np.max(np.hypot(np.diff(X), np.diff(Y)))) < 1 / 200


def cells(s):
    """The cells (i, j), the squares [i s, (i + 1) s] x [j s, (j + 1) s], that meet the sampled curve."""
    out = set()
    for x, y in zip(X, Y):
        i, j = math.floor(x / s), math.floor(y / s)
        out.add((i, j))
        # a sample on a grid line lies in the squares on both sides
        for di in ((-1, 0) if abs(x / s - round(x / s)) < 1e-12 else (0,)):
            for dj in ((-1, 0) if abs(y / s - round(y / s)) < 1e-12 else (0,)):
                out.add((i + di, j + dj))
    return sorted(out)


C4, C16 = cells(1 / 4), cells(1 / 16)
A4, A16 = len(C4) / 16, len(C16) / 256
assert 3 < A4 / A16 < 5
assert abs(A4 / (4 / math.pi * LENGTH / 4) - 1) < 0.1 and abs(A16 / (4 / math.pi * LENGTH / 16) - 1) < 0.1

ALT = ("Two panels with the same closed curve, a rounded shape with three lobes. On the left it is covered by the "
       f"{len(C4)} grid squares of side one quarter that it meets, of total area {A4:.2f}. On the right by the "
       f"{len(C16)} squares of side one sixteenth, of total area {A16:.2f}, a thin band along the curve.")


@figure("g4-pou-mini-sard", size=(FULL, 2.9), panels=2, alt=ALT)
def mini_sard(a, b):
    for ax, cs, s, area in ((a, C4, 1 / 4, A4), (b, C16, 1 / 16, A16)):
        for i, j in cs:
            sq = [(i * s, j * s), ((i + 1) * s, j * s), ((i + 1) * s, (j + 1) * s), (i * s, (j + 1) * s)]
            ax.region(sq, color="series1", k=0.7, edge="series1", width=0.3)
        ax.path(list(zip(X[::20], Y[::20])), color="ink", width=0.9, closed=True)
        ax.text((0.0, -1.65), f"{len(cs)} squares of side 1/{round(1 / s)}, total area {area:.2f}")
        ax.view(-2.2, 2.2, -1.8, 1.45)
