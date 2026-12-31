"""D13, Chapter 12, fig:har-shi. The Shi arrangement S_3 (left: x_i - x_j = 0, 1 for i < j) and the Catalan
arrangement C_3 (right: x_i - x_j = -1, 0, 1), drawn in the plane U = {x_1 + x_2 + x_3 = 0} of R^3 in an orthonormal
basis of U. The braid lines x_i = x_j are thick. Checked below: each line is computed in the basis of U, all points of
intersection lie well inside the drawn disc, and the sign vectors of a fine grid of points of U give 16 pieces for S_3
and 30 pieces for C_3, the values (-1)^3 chi(-1) of t (t - 3)^2 and t (t - 4)(t - 5) from thm:har-shi and
prop:har-catalan (on U the factor t is dropped: 16 = 4^2 and 30 = 5 * 6)."""

import math
from itertools import combinations

import numpy as np

from mhb.figlib import figure

F = np.array([[1, -1, 0], [1, 1, -2]], dtype=float)
F[0] /= np.linalg.norm(F[0])
F[1] /= np.linalg.norm(F[1])


def lines(shifts):
    """The lines n . y = c of U, one for each pair i < j and each shift c."""
    out = []
    for i, j in combinations(range(3), 2):
        nrm = F @ (np.eye(3)[i] - np.eye(3)[j])
        for s in shifts:
            out.append((nrm, float(s)))
    return out


SHI = lines([0, 1])
CAT = lines([-1, 0, 1])
assert len(SHI) == 6 and len(CAT) == 9
R = 2.0


def meets(ls):
    pts = []
    for (n1, c1), (n2, c2) in combinations(ls, 2):
        M = np.array([n1, n2])
        if abs(np.linalg.det(M)) > 1e-9:
            pts.append(np.linalg.solve(M, [c1, c2]))
    return pts


for ls in (SHI, CAT):
    assert max(np.linalg.norm(q) for q in meets(ls)) < 0.75 * R


def pieces(ls, half=8.0, step=0.004):
    g = np.arange(-half, half, step) + 0.00123
    X, Y = np.meshgrid(g, g + 0.00071)
    code = np.zeros(X.shape, dtype=np.int64)
    for k, (nrm, c) in enumerate(ls):
        code |= ((nrm[0] * X + nrm[1] * Y > c).astype(np.int64) << k)
    return len(np.unique(code))


assert pieces(SHI) == 16 == 4 ** 2
assert pieces(CAT) == 30 == 5 * 6


def chord(nrm, c):
    m = np.linalg.norm(nrm)
    y0 = c * nrm / m ** 2
    d = np.array([-nrm[1], nrm[0]]) / m
    h = math.sqrt(R * R - float(y0 @ y0))
    return tuple(y0 - h * d), tuple(y0 + h * d)


OX = 4.6

ALT = ("Two discs of the plane, each crossed by lines in three directions at 60 degrees. Left: in each direction a "
       "thick line through the center and one thin parallel line beside it, six lines in all, which cut the plane "
       "into 16 pieces. Right: in each direction a thick line through the center and a thin parallel line on each "
       "side, nine lines in all, which cut the plane into 30 pieces.")


@figure("d13-har-shi", size=(5.0, 2.45), aspect="equal", alt=ALT)
def shi(c):
    for k, (ls, name) in enumerate([(SHI, "\\mathcal{S}_3"), (CAT, "\\mathcal{C}_3")]):
        ox = k * OX
        for nrm, s in ls:
            p, q = chord(nrm, s)
            braid = s == 0
            c.segment((ox + p[0], p[1]), (ox + q[0], q[1]), color="accent" if braid else "ink",
                      width=1.6 if braid else 0.7)
        c.label((ox, -R - 0.35), name, pos="center")
