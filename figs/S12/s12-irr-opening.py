"""S12, Chapter 8, fig:irr-opening. A square floor tile with a side of 1 m and its diagonal, and under it a ruler
with a mark at each tenth of a metre. The diagonal is laid on the ruler: it ends between the marks 1.4 and 1.5.

Method: the tile is the unit square; the diagonal has the length 2 ** 0.5, and the code checks that it lies
strictly between 1.4 and 1.5 (1.4^2 = 1.96 < 2 < 2.25 = 1.5^2) before it draws the copy on the ruler.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import LIGHT, ruler, square  # noqa: E402

from mhb.figlib import figure  # noqa: E402

D = 2 ** 0.5
assert 1.4 ** 2 < 2 < 1.5 ** 2 and 1.4 < D < 1.5
RY = -0.45


@figure("s12-irr-opening", size=(2.6, 2.4), alt="A square tile with a side of 1 metre and its diagonal drawn in colour. Under the tile a ruler from 0 to 1.6 metres with marks at each tenth. A copy of the diagonal on the ruler ends between the marks 1.4 and 1.5.")
def opening(c):
    square(c, 0, 0, 1, fill=LIGHT)
    c.segment((0, 0), (1, 1), color="accent", width=1.2)
    c.label((0.5, 0.5), "?", pos="above left", color="accent", math=False, size="large")
    c.label((0.5, 1), r"1\ \text{m}", pos="above")
    c.label((1, 0.5), r"1\ \text{m}", pos="right")
    marks = [k / 10 for k in range(17)]
    ruler(c, 0, 1.6, RY, marks, ["0", "", "", "", "", "0.5", "", "", "", "", "1", "", "", "", "", "1.5", ""])
    c.segment((0, RY + 0.12), (D, RY + 0.12), color="accent", width=1.2)
    c.tick((D, RY + 0.12), (0, 1), length=6.0, color="accent", width=0.8)
