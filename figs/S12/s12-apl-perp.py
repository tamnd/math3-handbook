"""S12, Chapter 1, fig:apl-perp. (a) Two lines cross, and one of the four angles is a right angle; then all four
are right angles. (b) At the point P of the line l, the line m is perpendicular to l; a second line n through P
makes 70 degrees with l, so it is not perpendicular to l.

Method: in (a) the lines are at the directions 0 and 90; the code checks that the four angles are 90 each. In (b)
the code checks that the angle of n with l is not 90.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, full_line, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = (0.0, 0.0)
D = [0, 90, 180, 270]
assert all(between(D[k], D[(k + 1) % 4]) == 90 for k in range(4))
N = 70
assert between(0, N) != 90


@figure("s12-apl-perp", size=(WIDE, 1.8), panels=2, share=False, alt="Two pictures. First, two crossing lines with a right angle mark in all four angles. Second, a line l with a point P, a perpendicular line m through P, and a slanted line n through P at 70 degrees to l.")
def apl_perp(a, b):
    kid(a)
    kid(b)
    full_line(a, O, 0, 1.5, 1.5)
    full_line(a, O, 90, 1.1, 1.1)
    for k in range(4):
        a.right_angle(O, polar(O, 1, D[k]), polar(O, 1, D[(k + 1) % 4]), s=7, color="accent" if k == 0 else "ink")
    a.text(polar(O, 0.3, 45), "given", pos="right", size="normalsize", color="accent")

    full_line(b, O, 0, 1.6, 1.6, name="l", pos="above")
    full_line(b, O, 90, 0.2, 1.3, name="m", pos="right", color="accent")
    full_line(b, O, N, 0.2, 1.38, name="n", pos="right")
    b.right_angle(O, polar(O, 1, 90), polar(O, 1, 180), s=7, color="accent")
    mark(b, O, 0, N, label=r"70^\circ", r=16, color="ink")
    b.point(O, "P", pos="below right")
