"""S6, Chapter 7, fig:rep-hundred-third. A hundred square shared by 3: 33 cells shaded, 33 cells hatched, 33 cells
white, and 1 cell in grey that is left over. Each share is 0.33 and a third of a hundredth.

Method: the cells are counted down each column; share k gets the cells 33k to 33k + 32, and the last cell (index 99)
is the one left over, 100 - 3 x 33 = 1.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import GREY, LIGHT, SHADE, THIN, hatch, kid, rect  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

SHARE, LEFT = divmod(100, 3)
assert SHARE == 33 and LEFT == 1
W = 3.0
S = W / 10


@figure("s6-rep-hundred-third", size=(HALF, 2.0), alt="A hundred square shared by 3. 33 cells are shaded, 33 are hatched and 33 are white. One cell in the corner is grey: it is left over.")
def hundred_third(c):
    kid(c)
    for i in range(100):
        col, row = divmod(i, 10)
        x, y = col * S, W - (row + 1) * S
        k = i // SHARE if i < 3 * SHARE else 3
        fill = [SHADE, LIGHT, "white", GREY][k]
        rect(c, x, y, x + S, y + S, fill=fill, width=THIN)
        if k == 1:
            hatch(c, x, y, x + S, y + S, step=0.1)
    rect(c, 0, 0, W, W, fill=None, width=1.1)
