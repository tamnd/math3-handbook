"""D1, Chapter 1, fig:function-arrows. The nine functions from {1, 2} to {a, b, c} as arrow diagrams.

The diagrams stand in a 3 by 3 grid: the row gives the value at 1 and the column the value at 2, and each diagram is
named by its word f(1)f(2). The method: the program lists all pairs of values with itertools.product, checks that
there are 3^2 = 9 functions and that the nine words are different, and draws the diagram of each one in its cell.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import column, dots, link  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

A = [1, 2]
B = ["a", "b", "c"]
FUNCS = list(product(B, repeat=len(A)))       # (f(1), f(2))
assert len(FUNCS) == len(B) ** len(A) == 9
assert len({"".join(f) for f in FUNCS}) == 9

ALT = ("Nine small arrow diagrams in a 3 by 3 grid. Each has the dots 1 and 2 on the left and a, b, c on the right, "
       "with one arrow from 1 and one arrow from 2. In the first row 1 goes to a, in the second row to b, in the third "
       "to c; in the first column 2 goes to a, in the second to b, in the third to c. Under each diagram is its word: "
       "aa, ab, ac, ba, bb, bc, ca, cb, cc.")

W, H = 1.55, 1.12      # the size of a cell of the grid


@figure("d1-function-arrows", size=(FULL, 3.5), alt=ALT)
def arrows(c):
    for f in FUNCS:
        i, j = B.index(f[0]), B.index(f[1])
        x0, y0 = j * W, -i * H
        c.rounded_rect(x0 + 0.04, y0 - 0.5, x0 + W - 0.04, y0 + 0.5, 0.06, color="light",
                       fill=tint("muted", 0.94) if (i + j) % 2 else "white")
        pa = dict(zip(A, column(x0 + 0.42, 2, 0.34, y0 + 0.1)))
        pb = dict(zip(B, column(x0 + 1.12, 3, 0.26, y0 + 0.1)))
        dots(c, list(pa.values()), [str(a) for a in A], side="left", size="footnotesize")
        dots(c, list(pb.values()), B, side="right", size="footnotesize")
        for a, v in zip(A, f):
            link(c, pa[a], pb[v], color="accent" if a == 1 else "ink")
        c.label((x0 + W / 2, y0 - 0.32), r"\mathit{" + "".join(f) + "}", pos="center", size="footnotesize")
