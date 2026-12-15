"""A2, Chapter 2, fig:quo-diamond. The four subspaces of the second isomorphism theorem.

U + W is on top, U and W in the middle and U cap W at the bottom; each edge joins a subspace to a larger one. The
two edges drawn in the first colour carry isomorphic quotients, (U + W)/W and U/(U cap W); so do the two edges in
the second colour. The program checks the dimensions on an example in R^6: U = span(e1, e2, e3) and W = span(e2,
e3, e4, e5), where dim U = 3, dim W = 4, dim (U cap W) = 2 and dim (U + W) = 5, so both first-colour quotients have
dimension 1 and both other quotients have dimension 2.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

E = np.eye(6)
U = E[:, [0, 1, 2]]
W = E[:, [1, 2, 3, 4]]
dU, dW = np.linalg.matrix_rank(U), np.linalg.matrix_rank(W)
dSum = np.linalg.matrix_rank(np.hstack([U, W]))
dCap = dU + dW - dSum           # the dimension of a sum, A1
assert (dU, dW, dSum, dCap) == (3, 4, 5, 2)
assert dSum - dW == dU - dCap == 1 and dSum - dU == dW - dCap == 2

TOP, LEFT, RIGHT, BOT = (0, 2), (-1.6, 1), (1.6, 1), (0, 0)
ALT = ("A diamond of four labels: U + W at the top, U on the left, W on the right and U intersect W at the bottom, "
       "joined by four edges. The edge from W up to U + W and the edge from U intersect W up to U are drawn in one "
       "colour and labelled with the quotients (U + W)/W and U/(U intersect W). The other two edges are drawn in a "
       "second colour and labelled (U + W)/U and W/(U intersect W).")


def edge(c, p, q, col, text, pos):
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    c.segment(p + 0.32 * d, q - 0.32 * d, color=col, width=style.CURVE)
    c.label((p + q) / 2, text, pos=pos, color=col, size="footnotesize")


@figure("a2-quo-diamond", size=(WIDE, 2.2), alt=ALT)
def diamond(c):
    edge(c, RIGHT, TOP, "series1", "(U + W)/W", "above right")
    edge(c, BOT, LEFT, "series1", r"U/(U \cap W)", "below left")
    edge(c, LEFT, TOP, "series2", "(U + W)/U", "above left")
    edge(c, BOT, RIGHT, "series2", r"W/(U \cap W)", "below right")
    c.label(TOP, "U + W", pos="center")
    c.label(LEFT, "U", pos="center")
    c.label(RIGHT, "W", pos="center")
    c.label(BOT, r"U \cap W", pos="center")
