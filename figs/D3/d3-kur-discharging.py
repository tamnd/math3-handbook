"""D3, Chapter 12, fig:kur-discharging. Wernicke's rule: each vertex of degree at least 7 sends 1/5 to each
neighbour of degree 5.

(a) A vertex of degree 5 with five neighbours of degree 7 on its link; arrows carry 1/5 inward. (b) A vertex of
degree 7 whose link has three neighbours of degree 5, at the places 0, 2 and 4 of the link, and four of degree 6 or
more; arrows carry 1/5 outward to the three. Each vertex shows its degree; the charge of the center before and after
is written below the wheel. The method: the program applies the rule and checks the charges of the caption, -1 + 5/5 = 0 and
1 - 3/5 = 2/5, and that no two degree-5 places on the link of (b) are consecutive.
"""

import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

LINK_A = [7, 7, 8, 7, 9]
LINK_B = [5, 6, 5, 7, 5, 6, 6]
FIFTH = Fraction(1, 5)


def final(d, link):
    charge = Fraction(d - 6)
    if d == 5:
        charge += FIFTH * sum(x >= 7 for x in link)
    if d >= 7:
        charge -= FIFTH * sum(x == 5 for x in link)
    return charge


assert final(5, LINK_A) == 0 and all(x >= 7 for x in LINK_A)
assert final(7, LINK_B) == Fraction(2, 5) and LINK_B.count(5) == 3
assert not any(LINK_B[i] == 5 == LINK_B[(i + 1) % 7] for i in range(7))

ALT = ("Two wheels. (a) A center of degree 5 with five neighbours of degree 7, 7, 8, 7 and 9 on a pentagon; an arrow "
       "labelled one fifth points from each neighbour to the center, and the center's charge goes from minus 1 to "
       "0. (b) A center of degree 7 with neighbours on a heptagon; three of them, not next to each other, have "
       "degree 5, and arrows labelled one fifth point to them from the center, whose charge goes from 1 to 2/5.")


def wheel(c, link, inward):
    pts = ring(len(link), 1.0)
    for i, p in enumerate(pts):
        edge(c, p, pts[(i + 1) % len(pts)], color="muted", width=style.VECTOR)
        edge(c, (0.0, 0.0), p, color="muted", width=style.VECTOR)
    for p, d in zip(pts, link):
        if (d >= 7) if inward else (d == 5):
            a, b = ((0.78 * p[0], 0.78 * p[1]), (0.3 * p[0], 0.3 * p[1]))
            c.arrow(*(a, b) if inward else (b, a), color="accent", width=style.CURVE)
            t = math.atan2(p[1], p[0]) + math.pi / len(link)
            m = (0.56 * math.cos(t), 0.56 * math.sin(t))
            c.label(m, r"\tfrac{1}{5}", pos="center", color="accent", size="small")
        c.point(p, str(d), pos="auto", r=2.4)
    c.point((0.0, 0.0), r=2.6)


@figure("d3-kur-discharging", size=(4.0, 2.0), panels=2, alt=ALT)
def discharging(a, b):
    wheel(a, LINK_A, True)
    a.label((0.0, -1.45), r"-1 \to 0", pos="center")
    wheel(b, LINK_B, False)
    b.label((0.0, -1.45), r"1 \to \tfrac{2}{5}", pos="center")
