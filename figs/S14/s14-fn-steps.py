"""S14, Chapter 1, fig:fn-steps. The table of y = 3x + 1 for x = 0 to 5: each step of 1 in the top row goes with a
step of 3 in the bottom row."""

from mhb.figlib import FULL, figure
from _s14 import hop, table

M, B = 3, 1
XS = [0, 1, 2, 3, 4, 5]


@figure("s14-fn-steps", size=(FULL * 0.75, 1.9), alt="A table with x = 0, 1, 2, 3, 4, 5 in the top row and y = 1, 4, 7, 10, 13, 16 in the bottom row. Curved arrows above the top row say +1 between each pair of columns. Curved arrows under the bottom row say +3.")
def steps(c):
    cell = table(c, [["x"] + [str(x) for x in XS], ["y"] + [str(M * x + B) for x in XS]], cw=0.75, rh=0.55)
    for j in range(1, len(XS)):
        (xa, ya), (xb, yb) = cell(0, j), cell(0, j + 1)
        hop(c, (xa + 0.08, 0.05), (xb - 0.08, 0.05), "+1", up=True)
        assert (M * XS[j] + B) - (M * XS[j - 1] + B) == M
        hop(c, (xa + 0.08, -1.15), (xb - 0.08, -1.15), f"+{M}", up=False)
