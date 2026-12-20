"""C5, Chapter 1, fig:dmx-scatter-matrix. The scatterplot matrix of the four body measurements of the 342 penguins.
Below the diagonal, panel (j, k) plots variable k across and variable j up, each scaled to its range, with one small
filled mark for each species: Adelie dots, Chinstrap triangles, Gentoo squares. The diagonal names the variables with
their ranges, and above it each cell gives the sample correlation. The program checks the six correlations: -0.24,
0.66, 0.60, -0.58, -0.47 and 0.87."""

import numpy as np

from _dmx import PENGUIN_SPECIES, penguins
from mhb.figlib import WIDE, figure

X, SP = penguins()
R = np.corrcoef(X, rowvar=False)
assert np.allclose([R[0, 1], R[0, 2], R[0, 3], R[1, 2], R[1, 3], R[2, 3]],
                   [-0.2351, 0.6562, 0.5951, -0.5839, -0.4719, 0.8712], atol=5e-5)
NAMES = ["bill length", "bill depth", "flipper", "body mass"]
UNITS = ["mm", "mm", "mm", "g"]
LO, HI = X.min(0), X.max(0)
assert np.array_equal(LO, [32.1, 13.1, 172, 2700]) and np.array_equal(HI, [59.6, 21.5, 231, 6300])
CELL, GAP = 1.0, 0.08

ALT = ("A 4 by 4 grid of cells for bill length, bill depth, flipper length and body mass. The diagonal cells name "
       "the variables and their ranges. The six cells below the diagonal are scatter plots of the 342 birds with "
       "a dot, a triangle or a square for the species. The six cells above give the correlations, from -0.58 to "
       "0.87. Flipper length and body mass lie close to a line.")


# Half the size of a mark in cell units, across and up: about 1.1 pt, for cells about 1.06 in wide and 0.85 in high.
MX, MY = 0.0145, 0.018
SHAPES = [[(np.cos(t), np.sin(t)) for t in np.arange(6) * np.pi / 3],
          [(0, 1.15), (-1.0, -0.6), (1.0, -0.6)],
          [(-0.85, -0.85), (0.85, -0.85), (0.85, 0.85), (-0.85, 0.85)]]


def mark(c, p, k):
    """A small filled mark for species k: a dot (a hexagon at this size), a triangle or a square. Each is one short
    filled path, which keeps the file small with 2052 marks."""
    c.polygon([(p[0] + MX * x, p[1] + MY * y) for x, y in SHAPES[k]], fill=f"series{k + 1}", color=None)


def at(j, k, u, v):
    """The point of cell (j, k), row j from the top and column k, for the fractions u across and v up."""
    return (k * CELL + GAP / 2 + u * (CELL - GAP), -j * CELL + GAP / 2 + v * (CELL - GAP))


@figure("c5-dmx-scatter-matrix", size=(WIDE, 3.4), aspect="auto", alt=ALT)
def scatter_matrix(c):
    U = (X - LO) / (HI - LO)
    for j in range(4):
        for k in range(4):
            x0, y0 = at(j, k, 0, 0)
            x1, y1 = at(j, k, 1, 1)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="light", width=0.4)
            if j == k:
                c.text(at(j, k, 0.5, 0.62), NAMES[j], size="footnotesize")
                lo = f"{LO[j]:g}"
                c.text(at(j, k, 0.5, 0.3), f"{lo} to {HI[j]:g} {UNITS[j]}", size="scriptsize", color="muted")
            elif j < k:
                c.text(at(j, k, 0.5, 0.5), f"{R[j, k]:.2f}".replace("-", "$-$"), size="small")
            else:
                for u, s in zip(U, SP):
                    mark(c, at(j, k, 0.04 + 0.92 * u[k], 0.04 + 0.92 * u[j]), PENGUIN_SPECIES.index(s))
