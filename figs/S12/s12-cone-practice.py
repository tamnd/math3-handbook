"""S12, Chapter 12, fig:cone-practice. Four solids for the exercises. (a) A square pyramid with the base side 6 cm
and the height 4 cm. (b) A cone with the radius 5 cm and the height 12 cm. (c) A bowl, a half ball with the radius
9 cm. (d) An ice cream: a cone 6 cm wide (radius 3 cm) and 10 cm high, filled, with a half ball of ice cream on
top.

Method: s12kit_cone.pyramid(), cone(), hemisphere() and cone() with hemisphere(); each solid is drawn to a scale of
its own (lengths times 0.33, 0.16, 0.13 and 0.2), so the four have a similar size on the page. The labels give the
true lengths. The code checks the shapes against the lengths in the labels.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import cone, hemisphere, proj, pyramid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

KA, KB, KC, KD = 0.33, 0.16, 0.13, 0.2
A, HA = 6 * KA, 4 * KA
RB, HB = 5 * KB, 12 * KB
RC = 9 * KC
RD, HD = 3 * KD, 10 * KD
assert abs(A / HA - 6 / 4) < 1e-12 and abs(HB / RB - 12 / 5) < 1e-12 and abs(HD / RD - 10 / 3) < 1e-12
OB, OC, OD = (3.3, 0.0), (6.0, 0.0), (8.5, 0.0)


def bar(c, x, y0, y1, text, pos="right"):
    c.segment((x, y0), (x, y1), color="muted", width=0.5)
    c.label((x, (y0 + y1) / 2), text, pos=pos, math=False, size="small")


@figure("s12-cone-practice", size=(FULL, 1.7), alt="Four solids. (a) A square pyramid with the base side 6 cm and the height 4 cm. (b) A cone with the radius 5 cm and the height 12 cm. (c) A bowl in the shape of a half ball of radius 9 cm. (d) An ice cream cone 6 cm wide and 10 cm high, with a half ball of ice cream on top.")
def practice(c):
    h = A / 2
    sq = [(-h, -h, 0.0), (h, -h, 0.0), (h, h, 0.0), (-h, h, 0.0)]
    pyramid(c, sq, (0.0, 0.0, HA))
    c.segment(proj((0, 0, HA)), proj((0, 0, 0)), width=0.5, dash="dashed")
    c.label((proj((-h, -h, 0)) + proj((h, -h, 0))) / 2, "6 cm", pos="below", math=False, size="small")
    bar(c, min(proj(p)[0] for p in sq) - 0.25, proj((0, 0, 0))[1], proj((0, 0, HA))[1], "4 cm", "left")
    cone(c, (0.0, 0.0, 0.0), RB, HB, o=OB)
    c.segment(proj((0, 0, HB), OB), proj((0, 0, 0), OB), width=0.5, dash="dashed")
    c.segment(proj((0, 0, 0), OB), proj((RB, 0, 0), OB), width=0.5)
    c.label(proj((RB, 0, 0), OB), "5 cm", pos="right", math=False, size="small")
    bar(c, proj((-RB, 0, 0), OB)[0] - 0.25, proj((0, 0, 0), OB)[1], proj((0, 0, HB), OB)[1], "12 cm", "left")
    hemisphere(c, (0.0, 0.0, RC), RC, up=False, o=OC)
    c.segment(proj((0, 0, RC), OC), proj((RC, 0, RC), OC), width=0.5)
    c.label((proj((0, 0, RC), OC) + proj((RC, 0, RC), OC)) / 2, "9 cm", pos="above", math=False, size="small")
    cone(c, (0.0, 0.0, HD), RD, -HD, o=OD)
    hemisphere(c, (0.0, 0.0, HD), RD, o=OD, hidden=False)
    y = proj((0, 0, HD + RD), OD)[1] + 0.25
    a, b = proj((-RD, 0, HD), OD)[0], proj((RD, 0, HD), OD)[0]
    c.segment((a, y), (b, y), color="muted", width=0.5)
    c.label(((a + b) / 2, y), "6 cm", pos="above", math=False, size="small")
    bar(c, proj((RD, 0, 0), OD)[0] + 0.3, proj((0, 0, 0), OD)[1], proj((0, 0, HD), OD)[1], "10 cm")
    for x, t in ((0.0, "(a)"), (OB[0], "(b)"), (OC[0], "(c)"), (OD[0], "(d)")):
        c.label((x, -1.0), t, pos="center", math=False)
