"""F14, Chapter 5, fig:brcr-copy. Naturality of the copy map, and its failure for a fair coin.

The program computes both sides for the coin and for a map of sets.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

from _hopf14 import comul
from _strings14 import box, strand

HALF = Fraction(1, 2)


def copied(f):
    return {(y, z): f[y] if y == z else Fraction(0) for y in f for z in f}


def twice(f):
    return {(y, z): f[y] * f[z] for y in f for z in f}


COIN = {"h": HALF, "t": HALF}
SURE = {"h": Fraction(1), "t": Fraction(0)}
assert copied(SURE) == twice(SURE) and copied(COIN) != twice(COIN)
assert set(twice(COIN).values()) == {Fraction(1, 4)} and copied(COIN)["h", "t"] == 0
assert all(sum(d[y, z] for z in COIN) == HALF for d in (copied(COIN), twice(COIN)) for y in COIN)

ALT = ("Left: an equation between two pictures, read from top to bottom. In the first one a strand goes into a box f and "
       "then splits at a dot. In the second one the strand splits at a dot, and there is a box f on each of the two "
       "strands. Right: two tables with the rows h and t and the columns h and t, with a sign for not equal between them. "
       "The first table has one half on the diagonal and 0 at the two other places. The second one has one quarter at "
       "each place.")


@figure("f14-brcr-copy", size=(FULL, 1.8), alt=ALT)
def copy(a):
    strand(a, [(0.5, 2.4), (0.5, 1.02)])
    comul(a, 0.0, 1.0, 0.6)
    for x in (0.0, 1.0):
        strand(a, [(x, 0.6), (x, 0.0)])
    box(a, (0.5, 1.7), "f")
    a.label((1.75, 1.2), "=", pos="center")
    strand(a, [(3.0, 2.4), (3.0, 1.9)])
    comul(a, 2.5, 3.5, 1.5)
    for x in (2.5, 3.5):
        strand(a, [(x, 1.5), (x, 0.0)])
        box(a, (x, 0.75), "f")
    for x0, table, name in ((5.2, copied(COIN), r"\mathrm{copy} \circ c"), (8.4, twice(COIN), r"c \otimes c")):
        for i, y in enumerate("ht"):
            a.label((x0 - 0.25, 1.65 - 0.9 * i), y, pos="center", size="small")
            a.label((x0 + 0.45 + 0.9 * i, 2.32), y, pos="center", size="small")
            for j, z in enumerate("ht"):
                v = table[y, z]
                u, w = x0 + 0.9 * j, 1.2 - 0.9 * i
                a.polygon([(u, w), (u + 0.9, w), (u + 0.9, w + 0.9), (u, w + 0.9)], color="muted", width=0.4)
                if v:
                    a.region([(u, w), (u + 0.9, w), (u + 0.9, w + 0.9), (u, w + 0.9)], color="accent", k=1 - float(v) * 0.7)
                a.label((u + 0.45, w + 0.45), "0" if not v else rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}",
                        pos="center", size="small")
        a.label((x0 + 0.9, -0.1), name, pos="center", size="small")
    a.label((7.5, 1.2), r"\neq", pos="center")
