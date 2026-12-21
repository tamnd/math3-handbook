"""C5, Chapter 12, fig:mcp-opening. The first six digits of the file, the same digits with the pixels hidden by the
mask of seed 12 at the fraction 1/2, and the digits completed by soft-impute at the last penalty of the path. The
program checks the 57646 observed entries of 115008 and the relative errors on the hidden entries, 0.555 for the
column means and 0.406 for soft-impute."""

import numpy as np

from _mcp import cells, digit_colour, digit_keys, digits_path, rel
from mhb.figlib import FULL, figure

X, M, MU, Y, LAMS, PATH = digits_path(0.5)
FILL = PATH[-1] + MU
assert M.sum() == 57646 and X.size == 115008
assert round(rel(np.broadcast_to(MU, X.shape), X, ~M), 3) == 0.555
assert round(rel(FILL, X, ~M), 3) == 0.406
SHOW = range(6)

ALT = ("Three rows of six grey squares of 8 by 8 cells, the digits 0 to 5. The top row is the images. In the middle "
       "row about half of the cells of each image are coloured to show that they are hidden. The bottom row is the "
       "completed images: each digit can be read again, a little blurred.")


@figure("c5-mcp-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    side, gap = 1.0, 0.25
    rows = [("image", lambda i: digit_keys(X[i])), ("observed", lambda i: digit_keys(X[i], M[i])),
            ("completed", lambda i: digit_keys(FILL[i]))]
    for r, (name, keys) in enumerate(rows):
        y0 = (2 - r) * (side + gap)
        c.text((-0.15, y0 + side / 2), name, pos="left", size="footnotesize")
        for k, i in enumerate(SHOW):
            cells(c, keys(i), digit_colour(), k * (side + gap), y0, side)
