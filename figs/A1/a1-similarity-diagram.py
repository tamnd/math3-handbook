"""A1, Chapter 6, fig:similarity-diagram. Two paths from [v]_B' to [T v]_B': the square behind A' = P^(-1) A P.

The bottom row holds the new coordinates and the top row the old ones. Along the bottom, A' = [T]_B' acts at once;
the other path goes up by P, across by A = [T]_B, and down by P^(-1). The method: the program checks the square on
the numbers of fig:two-bases-one-map, A = [[2, 1], [1, 2]] and P with the columns (1, 1), (1, -1), for a few
vectors, and places the four corners on a grid.
"""

import numpy as np

from mhb.figlib import figure

A = np.array([[2.0, 1.0], [1.0, 2.0]])
P = np.array([[1.0, 1.0], [1.0, -1.0]])
A2 = np.linalg.inv(P) @ A @ P
for x in ((1.0, 0.0), (0.0, 1.0), (2.0, -3.0)):
    x = np.array(x)
    assert np.allclose(A2 @ x, np.linalg.solve(P, A @ (P @ x)))     # both paths agree
W, H, G = 3.4, 1.5, 0.55                                            # width, height, gap at the corners
NODES = {"vB": (0, H), "TvB": (W, H), "vB2": (0, 0), "TvB2": (W, 0)}
TEXT = {"vB": r"[\mathbf{v}]_{\mathcal{B}}", "TvB": r"[T\mathbf{v}]_{\mathcal{B}}",
        "vB2": r"[\mathbf{v}]_{\mathcal{B}'}", "TvB2": r"[T\mathbf{v}]_{\mathcal{B}'}"}


ALT = ("Four labels at the corners of a square. Top: [v] in B, an arrow A = [T] in B, then [T v] in B. Bottom: [v] "
       "in B prime, an arrow A prime = [T] in B prime, then [T v] in B prime. An arrow P goes up the left side, P "
       "inverse down the right.")


@figure("a1-similarity-diagram", size=(3.0, 1.55), alt=ALT)
def similarity(c):
    for k, p in NODES.items():
        c.label(p, TEXT[k], pos="center")
    (x0, y1), (x1, y0) = NODES["vB"], NODES["TvB2"]
    c.arrow((x0, y0 + 0.3), (x0, y1 - 0.3), label="P", pos="left", at=0.5)
    c.arrow((x0 + G, y1), (x1 - G, y1), label=r"A = [T]_{\mathcal{B}}", pos="above", at=0.5)
    c.arrow((x1, y1 - 0.3), (x1, y0 + 0.3), label="P^{-1}", pos="right", at=0.5)
    c.arrow((x0 + G, y0), (x1 - G, y0), label=r"A' = [T]_{\mathcal{B}'}", pos="below", at=0.5, color="accent")
