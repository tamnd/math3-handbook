"""D9, Chapter 1, fig:wcub-restriction. The selector f(x) = x2 when x1 = 1 and x3 when x1 = -1, drawn on the two faces
x1 = 1 and x1 = -1 of the cube. Checked: f agrees with (x2 + x3 + x1 x2 - x1 x3) / 2 at all eight points, and its
restrictions to the faces are x2 and x3."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from itertools import product  # noqa: E402


def f(x1, x2, x3):
    return x2 if x1 == 1 else x3


for x1, x2, x3 in product((1, -1), repeat=3):
    assert 2 * f(x1, x2, x3) == x2 + x3 + x1 * x2 - x1 * x3
assert all(f(1, a, b) == a and f(-1, a, b) == b for a, b in product((1, -1), repeat=2))

ALT = ("Two squares side by side, the faces of the cube where the first sign is plus and where it is minus. Each corner "
       "carries the two other signs. In the left square the two corners where x_2 is minus are filled; "
       "in the right square the two corners where x_3 is minus are filled. Below the squares stand x_2 "
       "and x_3.")


def at(x2, x3):
    """The corner (1, 1) is at the lower left; x_2 runs to the right, x_3 up."""
    return ((1 - x2), (1 - x3))


def signs(*x):
    return "".join("{+}" if t == 1 else "{-}" for t in x)


@figure("d9-wcub-restriction", size=(4.2, 2.3), panels=2, aspect="equal", alt=ALT)
def draw(p, q):
    for c, z, name in ((p, 1, r"x_1 = 1\colon\ f_z = x_2"), (q, -1, r"x_1 = -1\colon\ f_z = x_3")):
        sq = [at(1, 1), at(-1, 1), at(-1, -1), at(1, -1)]
        c.polygon(sq, color="ink", width=style.CTRL)
        for x2, x3 in product((1, -1), repeat=2):
            c.point(at(x2, x3), signs(x2, x3), pos=("below" if x3 == 1 else "above"), hollow=f(z, x2, x3) == 1,
                    r=2.6, size="footnotesize")
        c.label((1, -0.55), name, pos="below", size="footnotesize")
