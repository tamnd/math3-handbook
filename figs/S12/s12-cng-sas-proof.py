"""S12, Chapter 5, fig:cng-sas-proof. The proof of the SAS test with moves. The triangle DEF has the marks of the
given parts: DE = AB, DF = AC and the angle at D equal to the angle at A. (a) A slide and a turn put A on D and B on
E, and C goes to C' on the other side of DE. (b) The flip in the line DE takes C' to F.

Method: D = (0, 0), E is 3 from D in the direction 20 degrees, and F is 2.2 from D in the direction 20 - 50. The
triangle ABC has A = (0, 0), B = (3, 0) and C at 2.2 in the direction 50. After the slide and the turn, C' is 2.2
from D in the direction 20 + 50. The code checks the given parts and that the flip of C' in DE is F.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, dist, draw_tri, flip, mark_angle, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = P(0, 0), P(3, 0)
C = polar(A, 2.2, 50)
D = P(0, 0)
E = polar(D, 3, 20)
F = polar(D, 2.2, -30)
C1 = polar(D, 2.2, 70)
assert abs(dist(D, E) - dist(A, B)) < 1e-9 and abs(dist(D, F) - dist(A, C)) < 1e-9
assert abs(angle_at(A, B, C) - angle_at(D, E, F)) < 1e-9
assert dist(flip(C1, D, E), F) < 1e-9


def given(ax, t, names, pos):
    draw_tri(ax, t)
    ax.equal_marks(t[0], t[1], n=1)
    ax.equal_marks(t[0], t[2], n=2)
    mark_angle(ax, t[0], t[1], t[2], r=10)
    ax.points(t, names, pos=pos)


@figure("s12-cng-sas-proof", size=(WIDE, 1.9), panels=2, alt="Two panels with a triangle DEF; marks show DE equal to AB, DF equal to AC, and the angle at D equal to the angle at A. First, the triangle ABC moved so that A is on D and B is on E; its third corner C prime is on the other side of DE from F. Second, the flip in the line DE takes C prime onto F.")
def sas(b, c):
    given(b, [D, E, F], ["D", "E", "F"], ["left", "above right", "below"])
    draw_tri(b, [D, E, C1], fill=None, dash="dashed")
    b.point(C1, "C'", pos="above")
    b.caption = "A on D and B on E"

    # in panel (b) the line DE goes on past D, so D sits above left, clear of it
    given(c, [D, E, F], ["D", "E", "F"], ["above left", "above right", "below"])
    c.segment(D - (E - D) * 0.15, E + (E - D) * 0.2, color="muted", dash="dashed")
    c.point(C1, "C'", pos="above", hollow=True)
    c.arrow(C1 + (F - C1) * 0.12, F - (F - C1) * 0.1, color="accent")
    c.caption = "the flip in DE"
