"""A20, Chapter 5, fig:afla-levels. The dominant integral weights of level k = 1, 2, 3 of the affine algebra of sl_3,
modulo C delta. Such a weight is m_0 Lambda_0 + m_1 Lambda_1 + m_2 Lambda_2 with integers m_i >= 0 and
a_0^vee m_0 + a_1^vee m_1 + a_2^vee m_2 = k, where the comarks of A_2^(1) are (1, 1, 1). The program computes the
comarks as the positive kernel vector of the transpose of the matrix of A_2^(1), lists the solutions, and places
(m_0, m_1, m_2) at the barycentre (m_0 P_0 + m_1 P_1 + m_2 P_2) / k of a triangle. Checked: the comarks are (1, 1, 1),
and the numbers of points are 3, 6, 10, the binomial numbers C(k + 2, 2)."""
import os
import sys
from math import comb, sqrt

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

A = ((2, -1, -1), (-1, 2, -1), (-1, -1, 2))
COMARKS = (1, 1, 1)
assert all(sum(A[i][j] * COMARKS[i] for i in range(3)) == 0 for j in range(3))   # A^T a^vee = 0
CORNERS = ((0.0, sqrt(3) / 2), (-0.5, 0.0), (0.5, 0.0))


def weights(k):
    return [(m0, m1, k - m0 - m1) for m0 in range(k + 1) for m1 in range(k + 1 - m0)
            if COMARKS[0] * m0 + COMARKS[1] * m1 + COMARKS[2] * (k - m0 - m1) == k]


LEVELS = (1, 2, 3)
assert [len(weights(k)) for k in LEVELS] == [comb(k + 2, 2) for k in LEVELS] == [3, 6, 10]


def place(m, k):
    return tuple(sum(m[i] * CORNERS[i][r] for i in range(3)) / k for r in range(2))


ALT = ("Three panels, (a) k = 1, (b) k = 2, (c) k = 3. Each shows an equilateral triangle with the corners k Lambda_0 "
       "at the top, k Lambda_1 at the bottom left and k Lambda_2 at the bottom right. Filled dots sit at the points "
       "with barycentric coordinates m_i / k: the three corners for k = 1, the corners and the midpoints of the sides "
       "for k = 2, and ten points for k = 3, the corners, two points on each side and the centre, which is "
       "Lambda_0 + Lambda_1 + Lambda_2.")


@figure("a20-afla-levels", size=(FULL, 2.0), panels=3, aspect="equal", alt=ALT)
def draw(a, b, c):
    for pan, k in zip((a, b, c), LEVELS):
        pan.view(-0.85, 0.85, -0.25, 1.1)
        pan.polygon(list(CORNERS), color="muted", width=0.5)
        for m in weights(k):
            pan.point(place(m, k), r=2.2)
        pre = "" if k == 1 else str(k)
        pan.label(CORNERS[0], pre + r"\Lambda_0", pos="above", size="scriptsize")
        pan.label(CORNERS[1], pre + r"\Lambda_1", pos="left", size="scriptsize")
        pan.label(CORNERS[2], pre + r"\Lambda_2", pos="right", size="scriptsize")
        pan.caption = "$k = %d$" % k
