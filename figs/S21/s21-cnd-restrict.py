"""S21, Chapter 8, fig:cnd-restrict (01-cnd-restrict.md).

Two dice, red along x and blue down the page. The news "the sum is 8" keeps the 5 cells (2,6), (3,5), (4,4),
(5,3), (6,2); the other 31 are greyed out. One kept cell, (4,4), is a double, so P(double | sum 8) = 1/5.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure

cells = [(r, b) for r in range(1, 7) for b in range(1, 7)]
B = [(r, b) for r, b in cells if r + b == 8]
AB = [(r, b) for r, b in B if r == b]
assert len(B) == 5 and AB == [(4, 4)] and Fraction(len(AB), len(B)) == Fraction(1, 5)


def box(r, b):
    x, y = r - 1, 6 - b
    return [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]


@figure("s21-cnd-restrict", size=(FULL * 0.45, 2.5), alt="A six by six table of the outcomes of two dice. All cells are grey except the five cells with sum 8, which run from the top right to the bottom left. Of these five white cells, the middle one, four and four, is shaded as a double.")
def restrict(c):
    for r, b in cells:
        if (r, b) not in B:
            c.region(box(r, b), color="light", k=0.0)
    for r, b in AB:
        c.region(box(r, b), color="accent", k=0.5)
    for r, b in cells:
        c.polygon(box(r, b), color="muted", width=0.4)
    for r, b in B:
        c.polygon(box(r, b), color="ink", width=1.2)
        c.label((r - 0.5, 6.5 - b), str(r + b), pos="center", size="footnotesize")
    for k in range(1, 7):
        c.label((k - 0.5, 6), str(k), pos="above", size="footnotesize")
        c.label((0, 6.5 - k), str(k), pos="left", size="footnotesize")
    c.text((3, 6.75), "red die", pos="above", size="footnotesize")
    c.text((-0.75, 3), "blue die", pos="left", size="footnotesize")
