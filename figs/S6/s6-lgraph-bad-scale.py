"""S6, Chapter 11, fig:lgraph-bad-scale. The same bean plant drawn twice. (a) The scale has equal gaps but the
numbers 0, 1, 2, 4, 8, 16 jump, so the line looks almost straight. (b) A good scale, from 0 to 16 in equal steps
of 1.

Method: in (a) each height is placed by linear interpolation between the uneven labels (so 12 sits halfway between 8
and 16); in (b) the heights go on frame() as usual. Asserts check the uneven labels and the interpolation.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LINE, kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WEEKS = list(range(7))
H = [F(0), F(3, 2), F(4), F(17, 2), F(12), F(27, 2), F(14)]
BAD = [0, 1, 2, 4, 8, 16]


def bad_pos(v):
    """The row (0 to 5) of the value v on the uneven scale, by straight-line interpolation between two labels."""
    for k in range(len(BAD) - 1):
        if BAD[k] <= v <= BAD[k + 1]:
            return k + F(v - BAD[k], BAD[k + 1] - BAD[k])
    raise AssertionError(v)


assert bad_pos(12) == F(9, 2) and bad_pos(4) == 3


@figure("s6-lgraph-bad-scale", size=(WIDE, 2.6), panels=2, share=False, alt="Two graphs of the same bean plant. The left one has the uneven scale 0, 1, 2, 4, 8, 16 and a wrong shape. The right one has the even scale 0, 2, 4 up to 16, with a line at each centimetre.")
def bad_scale(a, b):
    kid(a, "footnotesize")
    kid(b, "footnotesize")
    w, h = 3.6, 2.6
    gap = w / 7
    a.path([(0, h + 0.35), (0, 0), (w + 0.3, 0)], color="ink", width=LINE, arrow="<->")
    for k, v in enumerate(BAD):
        y = h * k / 5
        a.segment((0, y), (w, y), color="light", width=0.4)
        a.segment((-0.08, y), (0, y), color="ink", width=0.6)
        a.label((-0.12, y), str(v), pos="left", size="footnotesize", gap=1.0)
    for i in WEEKS:
        a.segment((gap * (i + 0.5), 0), (gap * (i + 0.5), -0.08), color="ink", width=0.6)
        a.label((gap * (i + 0.5), -0.12), str(i), pos="below", size="footnotesize", gap=1.0)
    pts = [(gap * (i + 0.5), h * float(bad_pos(v)) / 5) for i, v in enumerate(H)]
    a.path(pts, color="accent", width=1.4)
    for p in pts:
        a.point(p, color="accent", r=2.4)
    a.text((w / 2, -0.7), "week", pos="center", size="footnotesize")
    a.text((0.1, h + 0.5), "height in cm", pos="right", size="footnotesize")
    X, Y = frame(b, [str(i) for i in WEEKS], 0, 16, 1, label_every=2, w=w, h=h, xname="week",
                 yname="height in cm", size="footnotesize")
    plot(b, X, Y, H)
    a.caption = "uneven scale: wrong"
    b.caption = "even scale: right"
