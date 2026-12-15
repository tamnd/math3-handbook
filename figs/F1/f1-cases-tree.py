"""F1, Chapter 3, fig:pf-cases-tree. A proof by cases that n(n + 1) is even for each integer n.

The root "n is an integer" splits into the cases "n even" and "n odd". In the first case n is a factor with a 2, in
the second case n + 1 is. Both branches end at "n(n + 1) is even". The program checks the claim for n from -50 to 50.
"""

from mhb.figlib import WIDE, figure, tint

assert all((n * (n + 1)) % 2 == 0 for n in range(-50, 51))

ALT = ("A tree. At the top a box: n is an integer. Two arrows go down to two boxes: n is even, n equals 2k; and n is "
       "odd, n equals 2k plus 1. Below each a box with the computation: n times n plus 1 equals 2 times k times 2k "
       "plus 1, and n times n plus 1 equals 2k plus 1 times 2 times k plus 1. Both arrows end at one box: n times n "
       "plus 1 is even.")

H = 0.36


def box(c, x, y, s, w, goal=False):
    c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.07, color="accent" if goal else "ink",
                   width=1.0 if goal else 0.6, fill=tint("accent", 0.85) if goal else "white")
    c.label((x, y), s, pos="center", size="footnotesize")


@figure("f1-cases-tree", size=(WIDE, 2.25), alt=ALT)
def tree(c):
    L, R = -1.05, 1.05
    box(c, 0, 0, r"n \in \mathbb{Z}", 1.0)
    box(c, L, -0.7, r"n = 2k", 1.4)
    box(c, R, -0.7, r"n = 2k + 1", 1.4)
    box(c, L, -1.4, r"n(n+1) = 2 \cdot k(2k+1)", 1.9)
    box(c, R, -1.4, r"n(n+1) = 2 \cdot (2k+1)(k+1)", 1.9)
    box(c, 0, -2.1, r"n(n+1) \text{ is even}", 1.6, goal=True)
    c.arrow((-0.2, -H / 2), (L + 0.2, -0.7 + H / 2), label=r"\text{even}", pos="above left")
    c.arrow((0.2, -H / 2), (R - 0.2, -0.7 + H / 2), label=r"\text{odd}", pos="above right")
    c.arrow((L, -0.7 - H / 2), (L, -1.4 + H / 2))
    c.arrow((R, -0.7 - H / 2), (R, -1.4 + H / 2))
    c.arrow((L + 0.3, -1.4 - H / 2), (-0.3, -2.1 + H / 2))
    c.arrow((R - 0.3, -1.4 - H / 2), (0.3, -2.1 + H / 2))
