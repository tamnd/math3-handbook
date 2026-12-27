"""F8, Chapter 2, fig:cpct-universal. The integers as a substructure of the rational numbers.

The program checks the facts in the picture: 1 + 2 = 3 holds in both structures, and y + y = 1 has the solution 1/2
in Q and no solution in Z.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure, tint

HALF = Q(1, 2)
assert Q(1) + Q(2) == Q(3) and all(q.denominator == 1 for q in (Q(1), Q(2), Q(3)))
assert HALF + HALF == 1 and HALF.denominator != 1 and not any(y + y == 1 for y in range(-1000, 1001))
BIG, SMALL = (0, 0, 9.0, 2.7), (0.4, 0.35, 5.3, 2.1)
AT = {"1": (1.3, 1.45), "2": (2.7, 1.45), "3": (4.1, 1.45), "h": (7.3, 1.45)}


def inside(p, b):
    return b[0] < p[0] < b[2] and b[1] < p[1] < b[3]


assert all(inside(AT[k], SMALL) for k in "123") and inside(AT["h"], BIG) and not inside(AT["h"], SMALL)

ALT = ("A large frame for the rational numbers with a smaller frame for the integers inside. The points 1, 2 and 3 "
       "lie in the small frame, with the equation 1 + 2 = 3 below them. The point 1/2 lies outside the small frame, "
       "with the equation 1/2 + 1/2 = 1 below it.")


@figure("f8-cpct-universal", size=(FULL * 0.9, 1.8), alt=ALT)
def universal(c):
    c.rounded_rect(*BIG, 0.18, color="ink", width=0.8, fill=tint("accent", 0.95))
    c.rounded_rect(*SMALL, 0.15, color="ink", width=0.8, fill=tint("accent", 0.82))
    c.label((BIG[2], BIG[3]), r"(\mathbb{Q}, +, -, 0)", pos="below left", size="small", gap=5)
    c.label((SMALL[2], SMALL[3]), r"\mathbb{Z}", pos="below left", size="small", gap=4)
    for k in "123":
        c.point(AT[k], r=2.2)
        c.label(AT[k], k, pos="above", size="small", gap=4)
    c.label((2.7, 0.9), "1 + 2 = 3", pos="center", size="small")
    c.point(AT["h"], r=2.2, color="accent")
    c.label(AT["h"], r"\tfrac{1}{2}", pos="above", size="small", gap=4, color="accent")
    c.label((7.3, 0.9), r"\tfrac{1}{2} + \tfrac{1}{2} = 1", pos="center", size="small", color="accent")
