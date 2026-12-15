"""S18, Chapter 1, fig:dbl-fold (01-dbl-chessboard.md).

A sheet seen from the side after 0 to 4 folds. After k folds the stack has 2^k layers and the width 4/2^k.
"""
from mhb.figlib import FULL, figure

T, GAP = 0.13, 0.7       # thickness of one layer (drawn larger than life), gap between stacks
widths = [4 / 2 ** k for k in range(5)]
layers = [2 ** k for k in range(5)]
xs = [sum(widths[:k]) + GAP * k for k in range(5)]
assert layers == [1, 2, 4, 8, 16] and abs(widths[4] - 0.25) < 1e-12


@figure("s18-dbl-fold", size=(FULL, 1.6), alt="Five stacks of paper seen from the side, after 0, 1, 2, 3 and 4 folds. They have 1, 2, 4, 8 and 16 layers. Each stack is half as wide and twice as thick as the one before.")
def fold(c):
    for k in range(5):
        x, w, m = xs[k], widths[k], layers[k]
        c.region([(x, 0), (x + w, 0), (x + w, m * T), (x, m * T)], color="series1", k=0.8)
        for j in range(m + 1):
            c.segment((x, j * T), (x + w, j * T), color="ink", width=0.4)
        c.segment((x, 0), (x, m * T), color="ink", width=0.4)
        c.segment((x + w, 0), (x + w, m * T), color="ink", width=0.4)
        c.label((x + w / 2, m * T), str(m), pos="above", size="footnotesize")
        c.text((x + w / 2, -0.05), f"{k} fold" + ("" if k == 1 else "s"), pos="below", size="footnotesize")
