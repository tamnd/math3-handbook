"""S7, Chapter 4, fig:symm-turn-test. The tracing paper test on a parallelogram. A copy on tracing paper (dashed)
is pinned at the centre and turned. (a) No turn: the copy lies on the shape. (b) After a quarter turn the copy does
not fit. (c) After a half turn it fits again, so the parallelogram has turn symmetry.

Method: the copy is rotate() of the corners about the centre O; the asserts check that the quarter turn does not
send the corners onto the corners and that the half turn does.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, rotate, same_set  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

BASE = [(-1.2, -0.55), (0.5, -0.55), (1.2, 0.55), (-0.5, 0.55)]
assert not same_set([rotate(p, (0, 0), 90) for p in BASE], BASE)
assert same_set([rotate(p, (0, 0), 180) for p in BASE], BASE)
XS = (0.0, 3.4, 6.8)


@figure("s7-symm-turn-test", size=(FULL, 1.65), alt="Three copies of a parallelogram with a pin at the centre and a dashed traced copy. In the first, the copy lies on the shape. In the second, the copy is turned a quarter turn and stands across the shape. In the third, the copy is turned a half turn and lies on the shape again.")
def symm_turn_test(c):
    kid(c, "normalsize")
    for x, deg, name in zip(XS, (0, 90, 180), ("(a) no turn", "(b) a quarter turn", "(c) a half turn")):
        shape = [(x + p[0], p[1]) for p in BASE]
        copy = [rotate(p, (x, 0), deg) for p in shape]
        c.polygon(shape, fill=LIGHT, width=0.9)
        c.polygon(copy, fill=None, color="accent", width=1.1, dash="dashed")
        c.point((x, 0), r=2.0)
        c.text((x, -1.55), name, size="normalsize")
    c.text((3.4, -1.9), "does not fit", size="normalsize")
    c.text((6.8, -1.9), "fits", size="normalsize")
    c.text((0.0, -1.9), "fits", size="normalsize")
