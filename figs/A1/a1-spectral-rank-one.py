"""A1, Chapter 12, fig:spectral-rank-one. S x computed piece by piece: S = 4 q1 q1^T + 2 q2 q2^T.

S = [[3, 1], [1, 3]], q1 = (1, 1)/sqrt 2, q2 = (-1, 1)/sqrt 2, x = (1, 0). (a) x splits into its projections
p1 = (q1 . x) q1 = (1/2, 1/2) and p2 = (q2 . x) q2 = (1/2, -1/2). (b) Each piece is stretched by its eigenvalue:
4 p1 = (2, 2) and 2 p2 = (1, -1). (c) The stretched pieces add up to S x = (3, 1). The method: the program computes
the pieces from eig_sym and checks the sum against S x.
"""

import numpy as np
from c12kit import axes2, eig_sym

from mhb.figlib import FULL, figure, style

S = np.array([[3, 1], [1, 3]])
LAM, Q = eig_sym(S)
X = np.array([1.0, 0.0])
P = [(Q[:, k] @ X) * Q[:, k] for k in range(2)]
assert np.allclose(P[0], (0.5, 0.5)) and np.allclose(P[1], (0.5, -0.5)) and np.allclose(P[0] + P[1], X)
SP = [LAM[k] * P[k] for k in range(2)]
assert np.allclose(SP[0], (2, 2)) and np.allclose(SP[1], (1, -1)) and np.allclose(SP[0] + SP[1], S @ X)
ALT = ("Three panels. The vector x = (1, 0) is split into its parts along q1 and q2; the parts are stretched by 4 and "
       "by 2; the stretched parts add up to S x = (3, 1).")


@figure("a1-spectral-rank-one", size=(FULL, 2.2), panels=3, alt=ALT)
def rank_one(a, b, c):
    for k in (a, b, c):
        k.view(-0.6, 3.3, -1.5, 2.4)
        axes2(k, 0)
        k.segment((-0.6, 0), (3.3, 0), color="muted", width=style.AXIS)
        k.segment((0, -1.5), (0, 2.4), color="muted", width=style.AXIS)
        for q in (Q[:, 0], Q[:, 1]):
            k.line(-3 * q, 3.4 * q, color="light")
    a.arrow((0, 0), X, color="ink", label=r"\mathbf{x}", pos="below")
    a.helper(P[0], X)
    a.helper(P[1], X)
    a.arrow((0, 0), P[0], color="accent", label=r"\mathbf{p}_1", pos="above left")
    a.arrow((0, 0), P[1], color="accent", label=r"\mathbf{p}_2", pos="below left")
    b.arrow((0, 0), SP[0], color="accent", label=r"4\mathbf{p}_1", pos="above left")
    b.arrow((0, 0), SP[1], color="accent", label=r"2\mathbf{p}_2", pos="below left")
    b.arrow((0, 0), P[0], color="muted", width=style.CTRL)
    b.arrow((0, 0), P[1], color="muted", width=style.CTRL)
    c.arrow((0, 0), SP[0], color="accent", label=r"4\mathbf{p}_1", pos="above left")
    c.arrow(SP[0], SP[0] + SP[1], color="accent", label=r"2\mathbf{p}_2", pos="right", at=0.5)
    c.arrow((0, 0), S @ X, color="ink", label=r"S\mathbf{x}", pos="below right")
    a.caption = "split along $\\mathbf{q}_1, \\mathbf{q}_2$"
    b.caption = "stretch by 4 and 2"
    c.caption = "add"
