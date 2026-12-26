"""P5, Chapter 1, fig:entr-grouping. One choice with the chances 1/2, 1/3, 1/6, and the same choice in two steps.

The program checks that the products along the paths of the second tree are the three chances, and that the entropies
agree: 1.459 = 1 + (1/2) 0.918.
"""

from fractions import Fraction as F
from math import isclose, log2

from mhb.figlib import FULL, figure


def H(*p):
    return sum(float(q) * log2(1 / q) for q in p)


assert F(1, 2) * F(2, 3) == F(1, 3) and F(1, 2) * F(1, 3) == F(1, 6)
assert isclose(H(F(1, 2), F(1, 3), F(1, 6)), 1 + H(F(2, 3), F(1, 3)) / 2)
assert isclose(H(F(1, 2), F(1, 3), F(1, 6)), 1.459, abs_tol=5e-4)

ALT = ("Two trees. In the left one, three branches leave the root and end at 1/2, 1/3 and 1/6. In the right one, two "
       "branches with the chance 1/2 leave the root. One of them ends at 1/2, and the other one splits again with the "
       "chances 2/3 and 1/3 and ends at 1/3 and 1/6.")


def half(c, p, q, words, pos):
    c.segment(p, q, width=0.9)
    if words:
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), words, pos=pos, gap=1.5)


@figure("p5-entr-grouping", size=(0.9 * FULL, 1.75), alt=ALT)
def grouping(c):
    ends = [(1.3, 0.8), (1.3, 0.0), (1.3, -0.8)]
    for q, name in zip(ends, (r"\tfrac12", r"\tfrac13", r"\tfrac16")):
        half(c, (0, 0), q, "", "above")
        c.point(q, name, pos="right", color="accent", lcolor="ink")
    c.point((0, 0))
    root, top, node = (2.5, 0.15), (3.8, 0.8), (3.8, -0.4)
    half(c, root, top, r"\tfrac12", "above left")
    half(c, root, node, r"\tfrac12", "below left")
    for q, step, name, pos in (((5.1, 0.0), r"\tfrac23", r"\tfrac13", "above left"),
                               ((5.1, -0.8), r"\tfrac13", r"\tfrac16", "below left")):
        half(c, node, q, step, pos)
        c.point(q, name, pos="right", color="accent", lcolor="ink")
    c.point(top, r"\tfrac12", pos="right", color="accent", lcolor="ink")
    c.point(root)
    c.point(node)
