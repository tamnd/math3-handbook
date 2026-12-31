"""A17, Chapter 2, fig:wmin-chain. The two chains in the proof of Wielandt's theorem for i = (1, 3) in R^3.

A = diag(3, 2, 1) with the eigenvectors u_1, u_2, u_3 along the axes. The rising chain is the line S_1 spanned by
s = (1, -0.2, 0.6)/|.| inside S_2 = R^3. The falling chain is W_1 = R^3 and the line W_2 spanned by u_3. The plane X
spanned by S_1 and W_2 is shaded, x_1 = s, and x_2 is the unit vector of X orthogonal to x_1. The method: the program
checks the conditions of the lemma on two chains, dim(S_l meet W_j) >= l - j + 1, and the conclusions
dim(X meet S_l) >= l and dim(X meet W_l) >= 2 - l + 1, by ranks, and that x_1, x_2 are orthonormal and lie in X.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

E = np.eye(3)
s = np.array([1.0, -0.2, 0.6])
s /= np.linalg.norm(s)
u3 = E[2]
x1 = s
x2 = u3 - (u3 @ x1) * x1
x2 /= np.linalg.norm(x2)
assert abs(x1 @ x2) < 1e-12 and np.isclose(x2 @ x2, 1)


def dim(M):
    return np.linalg.matrix_rank(np.atleast_2d(M), tol=1e-9)


def meet(P, Q):
    """The dimension of the meet of the spans of the rows of P and Q."""
    return dim(P) + dim(Q) - dim(np.vstack([P, Q]))


S = [s[None, :], E]
W = [E, u3[None, :]]
X = np.vstack([x1, x2])
assert dim(X) == 2 and dim(np.vstack([X, s, u3])) == 2
for l in range(2):
    for j in range(l + 1):
        assert meet(S[l], W[j]) >= l - j + 1
    assert meet(X, S[l]) >= l + 1 and meet(X, W[l]) >= 2 - l

ALT = ("Three axes u 1, u 2, u 3 in space. A line S 1 through the origin, and the vertical line W 2 along u 3. A "
       "shaded plane X contains both lines. Two unit arrows start at the origin in the plane X: x 1 along S 1, and "
       "x 2 at a right angle to it, pointing upwards.")


@figure("a17-wmin-chain", size=(FULL, 2.8), view=(-40, 20), alt=ALT)
def chain(cv):
    cv.axes3(length=1.5, labels=("u_1", "u_2", "u_3"))
    h = 1.1
    cv.polygon3([h * (x1 + x2), h * (-x1 + x2), h * (-x1 - x2), h * (x1 - x2)], fill="accent", k=0.86,
                edge="muted")
    cv.segment3(-1.6 * s, 1.6 * s, color="ink", width=style.VECTOR)
    cv.segment3(-1.3 * u3, 1.3 * u3, color="ink", width=style.VECTOR, dash="dashed")
    cv.arrow3((0, 0, 0), x1, color="accent", width=style.CURVE, label="x_1", pos="above left")
    cv.arrow3((0, 0, 0), x2, color="accent", width=style.CURVE, label="x_2", pos="below left")
    cv.label(1.6 * s, "S_1", pos="right")
    cv.label(-1.0 * u3, "W_2", pos="left")
    cv.label(h * (x1 - x2), "X", pos="below right", gap=4)
