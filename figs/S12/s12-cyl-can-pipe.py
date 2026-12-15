"""S12, Chapter 11, fig:cyl-can-pipe. (a) A can 7 cm wide and 11 cm high. (b) A piece of water pipe 50 cm long: the
outer radius is 5 cm and the inner radius 4 cm, so the cut across it is a ring.

Method: the can is s12kit_cyl.cylinder() at the scale 1 to 4 (units of 4 cm, rounded at the labels). The pipe stands
on its end and is drawn at the scale 1 to 10 across and 1 to 20 along; the hole is the inner ellipse of the top end,
filled white, with the two radii drawn on it. The code checks the volume of the can, 423.3 cubic centimetres,
and the area of the ring, 9 pi square centimetres.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import E1, cylinder, ellipse, proj  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

assert abs(math.pi * 3.5 ** 2 * 11 - 423.3) < 0.05
assert abs(math.pi * (5 ** 2 - 4 ** 2) - 9 * math.pi) < 1e-12
CR, CH = 3.5 / 4, 11 / 4
PR, PI_, PH = 0.5 * 2, 0.4 * 2, 50 / 20


U = (E1[0] / math.hypot(E1[0], E1[1]), E1[1] / math.hypot(E1[0], E1[1]))


def across(r, z):
    return proj((-r * U[0], -r * U[1], z)), proj((r * U[0], r * U[1], z))


@figure("s12-cyl-can-pipe", size=(WIDE, 1.9), panels=2, share=False, alt="Two panels. In the first, a can 7 centimetres wide and 11 centimetres high. In the second, a short piece of water pipe stands on its end. It is 50 centimetres long, its outer radius is 5 centimetres and its inner radius is 4 centimetres, so its end is a ring.")
def can_pipe(a, b):
    cylinder(a, (0, 0, 0), CR, CH)
    p, q = across(CR, CH)
    a.segment(p, q, color="ink", width=0.6, arrow="<->")
    a.text(proj((0, 0, CH)) + (0, CR * 0.38), "7 cm", pos="above")
    a.text(across(CR, CH / 2)[0], "11 cm", pos="left")
    a.caption = "a can"
    cylinder(b, (0, 0, 0), PR, PH)
    b.polygon(ellipse((0, 0, PH), PI_), fill="white", width=0.6)
    c0 = proj((0, 0, PH))
    b.point(c0, r=1.2)
    b.segment(c0, across(PR, PH)[1], width=0.5)
    b.segment(c0, across(PI_, PH)[0], width=0.5)
    b.text(across(PR, PH)[1], "5 cm", pos="right")
    mid = (c0 + across(PI_, PH)[0]) / 2
    tag = mid + (-0.25, PR * 0.38 + 0.25)
    b.segment(mid, tag, width=0.4)
    b.text(tag, "4 cm", pos="above")
    b.text(across(PR, PH / 2)[0], "50 cm", pos="left")
    b.caption = "a pipe"
