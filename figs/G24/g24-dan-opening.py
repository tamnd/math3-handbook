"""G24, Chapter 1, fig:dan-opening: one problem, two pictures.

Two circles meet at A and B. A line through A meets them again at C and D, and a line through B meets them again at E
and F. In (a) A is between C and D, and in (b) it is not. In both pictures CE and DF are parallel. The method: the
circles are fixed, the points are computed with g24kit, and the program asserts the betweenness of each picture and
that the directed angle from CE to DF is 0.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circles_meet, dline, point_out, pt, same_mod180, second_point  # noqa: E402

from mhb.figlib import figure  # noqa: E402

C1 = (pt(-0.8, 0.0), 1.0)
C2 = (pt(0.75, 0.0), 1.25)
A, B = circles_meet(C1, C2)
assert A[1] > 0 > B[1]


def between(P, X, Y):
    """P is between X and Y on one line."""
    return float((X - P) @ (Y - P)) < 0


def picture(c, da, db, a_between):
    C, D = second_point(A, A + da, C1), second_point(A, A + da, C2)
    E, F = second_point(B, B + db, C1), second_point(B, B + db, C2)
    assert between(A, C, D) == a_between
    assert same_mod180(dline(C, E, D, F), 0.0)
    c.circle(*C1, color="ink")
    c.circle(*C2, color="ink")
    ends = sorted([A, C, D], key=lambda P: float(P @ da))
    c.segment(ends[0], ends[-1], color="muted")
    ends = sorted([B, E, F], key=lambda P: float(P @ db))
    c.segment(ends[0], ends[-1], color="muted")
    c.segment(C, E, color="accent", width=1.3)
    c.segment(D, F, color="accent", width=1.3)
    c.point(A, "A", pos=90)
    c.point(B, "B", pos=-90)
    for P, name, centre in ((C, "C", C1[0]), (E, "E", C1[0]), (D, "D", C2[0]), (F, "F", C2[0])):
        point_out(c, P, name, centre)


ALT = ("Two panels, each with two overlapping circles that meet at A at the top and B at the bottom. A grey line "
       "through A meets the left circle again at C and the right circle again at D; a grey line through B meets "
       "them again at E and F. The segments CE and DF are drawn thick, and they are parallel. In (a) A lies between "
       "C and D. In (b) the line through A runs down into the overlap, and C and D are on the same side of A.")


@figure("g24-dan-opening", size=(5.0, 2.3), panels=2, alt=ALT)
def opening(a, b):
    picture(a, pt(1.0, 0.3), pt(1.0, -0.15), True)
    a.caption = r"$A$ between $C$ and $D$"
    picture(b, pt(0.45, -1.0), pt(1.0, 0.25), False)
    b.caption = r"$A$ not between $C$ and $D$"
