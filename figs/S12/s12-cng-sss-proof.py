"""S12, Chapter 5, fig:cng-sss-proof. The proof of the SSS test: (a) the triangles ABC and DEF with three pairs of
equal sides; (b) after the moves, A is on D, B is on E, and C' is on the same side of DE as F. If C' were not F, the
points D and E would both be on the perpendicular bisector of C'F, dashed. The picture shows that they are not.

Method: D = (0, 0), E = (3.4, 0), F = (1.2, 1.9). C' is a point on the same side, (2.8, 2.0), only for the
picture. The code checks the equal sides of (a), and that D and E are not as far from C' as from F.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, dist, draw_tri, flip, mid, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

D, E, F = P(0, 0), P(3.4, 0), P(1.2, 1.9)
ABC = [turn(p, P(0, 0), 25) + P(0.6, -0.4) for p in (D, E, F)]
ABC = [flip(p, P(0, 5), P(1, 5)) - P(0, 7.2) for p in ABC]
CC = P(2.8, 2.0)
for i in range(3):
    j = (i + 1) % 3
    assert abs(dist(ABC[i], ABC[j]) - dist((D, E, F)[i], (D, E, F)[j])) < 1e-9
assert abs(dist(D, CC) - dist(D, F)) > 0.1 and abs(dist(E, CC) - dist(E, F)) > 0.1
N = mid(CC, F)
U = turn(F, N, 90) - N


def marks(ax, t):
    ax.equal_marks(t[0], t[1], n=1)
    ax.equal_marks(t[1], t[2], n=2)
    ax.equal_marks(t[2], t[0], n=3)


@figure("s12-cng-sss-proof", size=(WIDE, 1.9), panels=2, alt="Two panels. First, triangles ABC and DEF with one, two and three strokes on matching sides. Second, the triangle DEF with a hollow point C prime above DE beside F, the segment from C prime to F, and its perpendicular bisector dashed; the bisector misses D and E.")
def sss(a, b):
    draw_tri(a, ABC)
    marks(a, ABC)
    a.points(ABC, ["A", "B", "C"], pos=["above left", "above right", "below"])
    T = [p + P(4.4, 0) for p in (D, E, F)]
    draw_tri(a, T)
    marks(a, T)
    a.points(T, ["D", "E", "F"], pos=["below left", "below right", "above"])
    a.caption = "three pairs of equal sides"

    draw_tri(b, [D, E, F])
    b.segment(D, CC, color="muted", dash="dashed")
    b.segment(E, CC, color="muted", dash="dashed")
    b.segment(F, CC, color="accent")
    b.segment(N - 1.5 * U, N + 0.9 * U, color="accent", dash="dashed")
    b.points([D, E, F], ["D", "E", "F"], pos=["below left", "below right", "above left"])
    b.point(CC, "C'", pos="right", hollow=True)
    b.caption = "if C' were not F"
