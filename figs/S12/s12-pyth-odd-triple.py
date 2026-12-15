"""S12, Chapter 9, fig:pyth-odd-triple. A square of 5 by 5 cells is a square of 4 by 4 cells and a strip round two
of its sides. The strip has 4 + 4 + 1 = 9 cells, and 9 = 3^2, so 3^2 + 4^2 = 5^2.

Method: the strip of a square of side b + 1 has 2b + 1 cells; the code checks this for b up to 50, and that for
b = 4 the strip has 9 = 3^2 cells.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import DARK, LIGHT, LINE  # noqa: E402

from mhb.figlib import figure  # noqa: E402

B = 4
for b in range(51):
    assert (b + 1) ** 2 - b * b == 2 * b + 1
assert 2 * B + 1 == 9 == 3 ** 2


def cell(c, x, y, fill):
    c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=fill, color="ink", width=0.4)


@figure("s12-pyth-odd-triple", size=(1.8, 1.8), alt="A square of 5 by 5 cells. The lower left 4 by 4 cells are light, and the 9 cells of the top row and the right column are dark.")
def odd_triple(c):
    for i in range(B + 1):
        for j in range(B + 1):
            cell(c, i, j, DARK if i == B or j == B else LIGHT)
    c.polygon([(0, 0), (B + 1, 0), (B + 1, B + 1), (0, B + 1)], color="ink", width=LINE)
    c.label((B / 2, B / 2), "16", halo=True)
    c.label((B + 0.5, B + 0.5), "9", halo=True)
