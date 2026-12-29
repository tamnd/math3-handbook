"""D9, Chapter 1, fig:wcub-majority. The majority of three signs on the cube {-1, 1}^3, with the filled corners at the value
-1. Checked: Maj3 has four corners with the value -1, the corners with at least two signs -1, and it agrees with the
expansion (x1 + x2 + x3 - x1 x2 x3) / 2 at all eight corners."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from itertools import product  # noqa: E402

CORNERS = list(product((1, -1), repeat=3))


def maj(x):
    return 1 if sum(x) > 0 else -1


for x in CORNERS:
    assert 2 * maj(x) == x[0] + x[1] + x[2] - x[0] * x[1] * x[2]
assert sorted(x for x in CORNERS if maj(x) == -1) == sorted(x for x in CORNERS if x.count(-1) >= 2)
assert sum(maj(x) == -1 for x in CORNERS) == 4

ALT = ("A cube drawn in perspective with a dot at each of its eight corners. Each corner carries three signs. The four "
       "corners with at least two minus signs are filled dots, and the other four are hollow dots.")


def at(x):
    """The corner (1, 1, 1) is at the lower left in front; x_1 runs to the right, x_2 to the back, x_3 up."""
    a, b, c = ((1 - t) / 2 for t in x)
    return (2.0 * a + 0.9 * b, 2.0 * c + 0.7 * b)


def signs(x):
    return "".join("{+}" if t == 1 else "{-}" for t in x)


HIDDEN = (1, -1, 1)      # the corner at the lower left in the back
EDGES = [(u, v) for u in CORNERS for v in CORNERS if u < v and sum(p != q for p, q in zip(u, v)) == 1]


@figure("d9-wcub-majority", size=(3.0, 2.4), aspect="equal", alt=ALT)
def draw(c):
    for u, v in EDGES:
        back = HIDDEN in (u, v)
        c.segment(at(u), at(v), color="muted" if back else "ink", width=style.CTRL, dash="dashed" if back else "solid")
    for x in CORNERS:
        front = x[1] == 1
        c.point(at(x), signs(x), pos=("below" if x[2] == 1 else "above") + (" left" if front else " right"),
                hollow=maj(x) == 1, r=2.6, size="footnotesize")
