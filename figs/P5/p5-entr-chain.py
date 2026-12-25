"""P5, Chapter 1, fig:entr-chain. The entropy of a pair as a bar that is cut in two ways.

The joint law is the table of ex:entr-table. The program checks the five numbers and the chain rule in both orders, with
the conditional entropies from their definition.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

T = np.array([[0.30, 0.10, 0.10], [0.05, 0.25, 0.20]])


def H(p):
    q = np.ravel(p)
    return float(-(q * np.log2(q)).sum())


HX, HY, HXY = H(T.sum(axis=1)), H(T.sum(axis=0)), H(T)
Y_X = sum(r.sum() * H(r / r.sum()) for r in T)
X_Y = sum(r.sum() * H(r / r.sum()) for r in T.T)
assert np.allclose([HX + Y_X, HY + X_Y], HXY)
assert np.allclose([HX, HY, HXY, Y_X, X_Y], [1, 1.581, 2.366, 1.366, 0.785], atol=5e-4)

ALT = ("A long bar with a brace above it and the length 2.366. The upper half of the bar is cut into H(X) = 1 and "
       "H(Y | X) = 1.366. The lower half is cut into H(Y) = 1.581 and H(X | Y) = 0.785.")


@figure("p5-entr-chain", size=(0.9 * FULL, 1.35), alt=ALT)
def chain(c):
    d = 0.27
    for x0, x1, y0, k, words in ((0, HX, 0, 0.65, "H(X) = 1"), (HX, HXY, 0, 0.88, r"H(Y \mid X) = 1.366"),
                                 (0, HY, -d, 0.65, "H(Y) = 1.581"), (HY, HXY, -d, 0.88, r"H(X \mid Y) = 0.785")):
        c.polygon([(x0, y0), (x1, y0), (x1, y0 + d), (x0, y0 + d)], fill=tint("accent", k), color="ink", width=0.7)
        c.label(((x0 + x1) / 2, y0 + d / 2), words, pos="center")
    c.brace((0, d + 0.03), (HXY, d + 0.03), "H(X, Y) = 2.366")
