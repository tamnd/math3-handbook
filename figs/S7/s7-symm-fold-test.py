"""S7, Chapter 4, fig:symm-fold-test. The fold test. (a) A heart with a line of symmetry: fold along the line and the
right half lies on the left half. (b) An L shape with a fold line up its middle: the image of the right half, drawn
dashed, does not lie on the left half, so this line is not a line of symmetry.

Method: the heart is the curve x = 16 sin(t)^3, y = 13 cos t - 5 cos 2t - 2 cos 3t - cos 4t, scaled; an assert
checks that its mirror image in the y axis is the curve itself. The dashed shape in (b) is reflect() of the L.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, mirror, reflect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402


def heart(t):
    return (0.09 * 16 * math.sin(t) ** 3,
            0.09 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)))


HEART = [heart(2 * math.pi * k / 144) for k in range(144)]
for k in range(1, 72):                        # the point at -t is the mirror image of the point at t
    p, q = HEART[k], HEART[144 - k]
    assert abs(p[0] + q[0]) < 1e-9 and abs(p[1] - q[1]) < 1e-9

L = [(4.0, -1.4), (5.8, -1.4), (5.8, -0.7), (4.7, -0.7), (4.7, 1.2), (4.0, 1.2)]
FOLD = 4.9
IMAGE = [reflect(p, (FOLD, 0), (FOLD, 1)) for p in L]
assert any(min(abs(p[0] - q[0]) + abs(p[1] - q[1]) for q in L) > 0.1 for p in IMAGE)


@figure("s7-symm-fold-test", size=(WIDE, 1.65), alt="A heart with a dash dot line down its middle. An L shape with a dash dot line down its middle, and a dashed copy of the L flipped over the line, which does not match the L.")
def symm_fold_test(c):
    kid(c, "normalsize")
    c.polygon(HEART, fill=LIGHT, width=0.9)
    mirror(c, (0, -1.6), (0, 1.25))
    c.text((0, -1.95), "(a) the halves match", size="normalsize")
    c.polygon(L, fill=LIGHT, width=0.9)
    c.polygon(IMAGE, fill=None, color="accent", width=0.9, dash="dashed")
    mirror(c, (FOLD, -1.6), (FOLD, 1.4))
    c.text((FOLD, -1.95), "(b) they do not match", size="normalsize")
