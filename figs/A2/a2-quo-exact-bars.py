"""A2, Chapter 2, fig:quo-exact-bars. Dimensions in a short exact sequence 0 -> U -> V -> W -> 0.

U = Q^2, V = Q^5, W = Q^3; f puts a vector of U in the first two places of V, and g keeps the last three entries.
The image of f is the kernel of g, f is one to one and g is onto, so the sequence is exact. The bar of V splits into
im f = ker g, of length dim U = 2, and the rest, of length dim W = 3. The program checks exactness with ranks.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style, tint

F = np.vstack([np.eye(2), np.zeros((3, 2))])         # 5 x 2
G = np.hstack([np.zeros((3, 2)), np.eye(3)])         # 3 x 5
assert np.allclose(G @ F, 0)                           # im f inside ker g
assert np.linalg.matrix_rank(F) == 2                   # f one to one
assert np.linalg.matrix_rank(G) == 3                   # g onto
assert 5 - np.linalg.matrix_rank(G) == np.linalg.matrix_rank(F)   # ker g no larger than im f
dU, dV, dW = 2, 5, 3
assert dV == dU + dW

H = 0.42
ALT = ("Three horizontal bars. The top bar U has length 2 and the bottom bar W has length 3. The middle bar V has "
       "length 5 and is split in two parts: the first part, of length 2 and in the colour of U, is the image of f "
       "and the kernel of g; the second part, of length 3, is in the colour of W. Dashed lines join the ends of U to "
       "the first part, and the second part to W.")


def bar(c, x0, x1, y, col):
    c.polygon([(x0, y), (x1, y), (x1, y + H), (x0, y + H)], fill=tint(col, 0.6), color=col, width=style.VECTOR)


@figure("a2-quo-exact-bars", size=(WIDE, 1.8), alt=ALT)
def bars(c):
    yU, yV, yW = 2.0, 1.0, 0.0
    bar(c, 0, dU, yU, "series1")
    bar(c, 0, dU, yV, "series1")
    bar(c, dU, dV, yV, "series2")
    bar(c, dU, dV, yW, "series2")
    for x in (0, dU):
        c.segment((x, yU), (x, yV + H), color="series1", width=style.CTRL, dash="dashed")
    for x in (dU, dV):
        c.segment((x, yV), (x, yW + H), color="series2", width=style.CTRL, dash="dashed")
    c.label((-0.1, yU + H / 2), r"U", pos="left")
    c.label((-0.1, yV + H / 2), r"V", pos="left")
    c.label((dV + 0.1, yW + H / 2), r"W", pos="right")
    c.label((dU / 2, yV + H / 2), r"\operatorname{im} f = \ker g", pos="center", size="footnotesize")
    c.label((dU + 0.2, yU + H / 2), r"f\colon U \to V", pos="right", size="footnotesize")
    c.label((dU - 0.2, yW + H / 2), r"g\colon V \to W", pos="left", size="footnotesize")
    c.label((dU / 2, yU + H / 2), "2", pos="center", size="footnotesize")
    c.label((dU + 1.5, yV + H / 2), "3", pos="center", size="footnotesize")
    c.label((dU + 1.5, yW + H / 2), "3", pos="center", size="footnotesize")
