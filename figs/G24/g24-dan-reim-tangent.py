"""G24, Chapter 1, fig:dan-reim-tangent: Reim's theorem when the line through A is a tangent.

Two circles meet at A and B. The line a touches the first circle at A, so C = A, and meets the second circle again at
D. A line through B meets the circles again at E and F. Then AE and DF are parallel; the program asserts it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circles_meet, dline, line_circle, point_out, pt, same_mod180, second_point, tangent_dir  # noqa: E402

from mhb.figlib import figure  # noqa: E402

C1 = (pt(-0.8, 0.0), 1.0)
C2 = (pt(0.75, 0.0), 1.25)
A, B = circles_meet(C1, C2)
assert A[1] > 0 > B[1]
da = tangent_dir(C1, A)
assert abs(float((A - C1[0]) @ da)) < 1e-9 and len(line_circle(A, A + da, C1)) == 1
D = second_point(A, A + da, C2)
db = pt(1.0, 0.35)
E, F = second_point(B, B + db, C1), second_point(B, B + db, C2)
assert same_mod180(dline(A, E, D, F), 0.0)

ALT = ("Two overlapping circles meet at A at the top and B at the bottom. A grey line touches the left circle at A "
       "and cuts the right circle again at D. A grey line through B meets the left circle again at E and the right "
       "circle again at F. The segments AE and DF are drawn thick, and they are parallel.")


@figure("g24-dan-reim-tangent", size=(3.0, 2.2), alt=ALT)
def reim_tangent(c):
    c.view(-2.0, 2.15, -1.4, 1.75)
    c.circle(*C1, color="ink")
    c.circle(*C2, color="ink")
    c.line(A, D, color="muted")
    c.line(E, F, color="muted")
    c.segment(A, E, color="accent", width=1.3)
    c.segment(D, F, color="accent", width=1.3)
    c.label(A - 0.55 * (D - A) / float(((D - A) @ (D - A)) ** 0.5), "a", pos=90)
    c.point(A, "A", pos=95)
    c.point(B, "B", pos=-90)
    point_out(c, E, "E", C1[0])
    c.point(D, "D", pos=10)
    c.point(F, "F", pos=-40)
