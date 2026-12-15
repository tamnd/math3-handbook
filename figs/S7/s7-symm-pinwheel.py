"""S7, Chapter 4, fig:symm-pinwheel. A paper pinwheel with four blades. (a) One blade is marked with a dot. (b) After
a quarter turn about the pin, the marked blade has moved to the next place, but the pinwheel looks the same as
before. The pinwheel has no line of symmetry.

Method: the blades are one blade and its turns by 90, 180 and 270 degrees (rotate()); the asserts check that a turn
of 90 degrees sends the corners onto the corners and that no line through the pin at a multiple of 15 degrees is a
line of symmetry.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, polar, reflect, rotate, same_set  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O1, O2 = (0.0, 0.0), (4.4, 0.0)
BLADE = [(0.0, 0.0), (1.2, 0.0), (1.2, 1.0), (0.35, 0.35)]


def blades(o, start):
    return [[rotate((o[0] + x, o[1] + y), o, start + 90 * k) for x, y in BLADE] for k in range(4)]


ALL = [p for b in blades(O1, 0) for p in b[1:]]
assert same_set([rotate(p, O1, 90) for p in ALL], ALL)
assert not any(same_set([reflect(p, O1, polar(O1, 1, 15 * k)) for p in ALL], ALL) for k in range(12))


@figure("s7-symm-pinwheel", size=(FULL, 1.75), alt="Two pinwheels with four blades. In the first, the blade at the right is marked with a dot. In the second, after a quarter turn, the marked blade is at the top, and the pinwheel looks the same.")
def symm_pinwheel(c):
    kid(c, "normalsize")
    for o, turn, name in ((O1, 0, "(a) start"), (O2, 90, "(b) after a quarter turn")):
        for k, b in enumerate(blades(o, 0)):
            c.polygon(b, fill=LIGHT, width=0.9)
        dot = rotate((o[0] + 0.95, o[1] + 0.45), o, turn)
        c.circle(dot, 0.11, fill="accent", color="ink", width=0.3)
        c.point(o, r=2.2)
        c.text((o[0], -1.6), name, size="normalsize")
    c.arc((2.2, -0.05), 0.55, -40, 220, color="accent", width=1.0)
    c.arrow(polar((2.2, -0.05), 0.55, 215), polar((2.2, -0.05), 0.55, 225), color="accent", width=1.0)
