"""P5, Chapter 2, fig:mutu-bars. The entropies of a pair of variables and their mutual information as bars.

The joint law is the table of Chapter 1, with the rows (0.3, 0.1, 0.1) and (0.05, 0.25, 0.2). The program computes all
quantities from the table, and checks the values of the caption and the three forms of the information.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

TABLE = np.array([[0.3, 0.1, 0.1], [0.05, 0.25, 0.2]])


def entropy(p):
    p = np.asarray(p).ravel()
    return float(-(p * np.log2(p)).sum())


PAIR, X, Y = entropy(TABLE), entropy(TABLE.sum(axis=1)), entropy(TABLE.sum(axis=0))
Y_X = float(sum(r.sum() * entropy(r / r.sum()) for r in TABLE))
X_Y = float(sum(c.sum() * entropy(c / c.sum()) for c in TABLE.T))
INFO = float((TABLE * np.log2(TABLE / np.outer(TABLE.sum(axis=1), TABLE.sum(axis=0)))).sum())
assert np.allclose([PAIR, X, Y, Y_X, X_Y, INFO], [2.366, 1, 1.581, 1.366, 0.785, 0.215], atol=6e-4)
assert np.allclose([X + Y - PAIR, X - X_Y, Y - Y_X], INFO)

ALT = ("Three rows of bars with the same total length 2.366. The first row is one bar for H(X, Y). The second row is "
       "H(X) with the length 1 and then H(Y | X). The third row is H(X | Y) with the length 0.785 and then H(Y). Two "
       "dashed lines at 0.785 and 1 mark the part where the bars for H(X) and H(Y) lie over each other. Below the "
       "three rows, between these two lines, a short solid bar shows this part: I(X; Y) = 0.215.")


@figure("p5-mutu-bars", size=(FULL, 2.2), aspect="auto", alt=ALT)
def bars(c):
    def bar(x0, x1, row, text, fill):
        c.polygon([(x0, row), (x1, row), (x1, row + 0.7), (x0, row + 0.7)], fill=fill, color="ink", width=0.7)
        c.label(((x0 + x1) / 2, row + 0.35), text, pos="center", size="footnotesize")

    bar(0, PAIR, 3, "H(X, Y) = 2.366", "white")
    bar(0, X, 2, "H(X) = 1", tint("accent", 0.75))
    bar(X, PAIR, 2, "H(Y \\mid X) = 1.366", "white")
    bar(0, X_Y, 1, "H(X \\mid Y) = 0.785", "white")
    bar(X_Y, PAIR, 1, "H(Y) = 1.581", tint("accent", 0.75))
    c.polygon([(X_Y, 0.3), (X, 0.3), (X, 0.7), (X_Y, 0.7)], fill="accent", color="accent", width=0.7)
    for x in (X_Y, X):
        c.segment((x, 0.3), (x, 2.7), color="accent", width=0.8, dash="dashed")
    c.label((X, 0.5), "I(X; Y) = 0.215", pos="right", size="footnotesize", gap=5)
