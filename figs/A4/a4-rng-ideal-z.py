"""A4, Chapter 1, fig:rng-ideal-z. The ideals 4Z, 6Z, their sum 4Z + 6Z = 2Z and their intersection 4Z ∩ 6Z = 12Z.

Each row is the number line from -12 to 24 with the elements of one ideal marked. A sum 4a + 6b of the first two rows
can be any even number, since gcd(4, 6) = 2 = 4 · (-1) + 6 · 1, and the common elements of the first two rows are the
multiples of lcm(4, 6) = 12. The program builds the four sets on the window and checks both equalities there.
"""

from math import gcd

from mhb.figlib import FULL, figure, style

LO, HI = -12, 24
W = range(LO, HI + 1)
I4 = {x for x in W if x % 4 == 0}
I6 = {x for x in W if x % 6 == 0}
SUM = {x for x in W if any((x - 4 * a) % 6 == 0 for a in range(-20, 20))}
assert SUM == {x for x in W if x % gcd(4, 6) == 0}
assert I4 & I6 == {x for x in W if x % 12 == 0}
ROWS = [(r"4\mathbb{Z}", I4, "ink"), (r"6\mathbb{Z}", I6, "ink"),
        (r"4\mathbb{Z} + 6\mathbb{Z} = 2\mathbb{Z}", SUM, "accent"),
        (r"4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}", I4 & I6, "accent")]
S = 0.13      # the unit of the number lines
G = 0.42      # the space between rows

ALT = ("Four horizontal number lines from -12 to 24, one above the other. The first marks the multiples of 4, the "
       "second the multiples of 6, the third, labelled 4Z + 6Z = 2Z, the even numbers, and the fourth, labelled "
       "4Z ∩ 6Z = 12Z, the numbers -12, 0, 12 and 24. Thin vertical guides at the multiples of 12 pass through all "
       "four lines.")


@figure("a4-rng-ideal-z", size=(FULL, 1.9), alt=ALT)
def ideals(c):
    for x in range(LO, HI + 1, 12):
        c.segment((x * S, 0.15), (x * S, -3 * G - 0.15), color="muted", width=style.CONSTR, dash="dotted")
    for r, (name, pts, col) in enumerate(ROWS):
        y = -r * G
        c.path([(LO * S - 0.1, y), (HI * S + 0.1, y)], color="muted", width=style.AXIS)
        for x in W:
            c.tick((x * S, y), length=1.5, color="muted")
        for x in sorted(pts):
            c.point((x * S, y), color=col, r=1.6)
        c.label((HI * S + 0.2, y), name, pos="right", size="scriptsize", color=col, gap=0)
    for x in range(LO, HI + 1, 6):
        c.label((x * S, -3 * G), str(x), pos="below", size="tiny", gap=4)
