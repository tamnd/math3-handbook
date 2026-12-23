"""T5, Chapter 5, fig:lext-opening. The levels of Q_2 and of Q_2(sqrt 2), with elements a + b sqrt 2 on each level.

The valuation of a + b sqrt 2 is half the order at 2 of its norm a^2 - 2b^2. The program computes the level of each
marked element.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def order(n):
    k = 0
    while n % 2 == 0:
        n, k = n // 2, k + 1
    return k


def level(a, b):
    return Fraction(order(a * a - 2 * b * b), 2)


SMALL = {0: "1, 3, 5", 1: "2, 6", 2: "4, 12", 3: "8"}
assert all(order(int(x)) == v for v, names in SMALL.items() for x in names.split(", "))
LARGE = [(0, r"3, \; 1 + \sqrt2", [(3, 0), (1, 1)]), (Fraction(1, 2), r"\sqrt2, \; 2 + \sqrt2", [(0, 1), (2, 1)]),
         (1, r"2, \; 2 + 2\sqrt2", [(2, 0), (2, 2)]), (Fraction(3, 2), r"2\sqrt2, \; 4 + 2\sqrt2", [(0, 2), (4, 2)]),
         (2, r"4, \; 4 + 4\sqrt2", [(4, 0), (4, 4)]), (Fraction(5, 2), r"4\sqrt2, \; 8 + 4\sqrt2", [(0, 4), (8, 4)]),
         (3, r"8, \; 8 + 8\sqrt2", [(8, 0), (8, 8)])]
assert all(level(a, b) == v for v, _, elements in LARGE for a, b in elements)
NAMES = {Fraction(1, 2): r"\frac12", Fraction(3, 2): r"\frac32", Fraction(5, 2): r"\frac52"}

ALT = ("Two columns of horizontal levels with level 0 at the top. Left, the field Q_2 has the levels 0, 1, 2, 3. Right, "
       "the field Q_2(sqrt 2) has the levels 0, 1/2, 1, 3/2, 2, 5/2, 3, with 1 + sqrt 2 on the level 0 and 2 + sqrt 2 on "
       "the level 1/2. The new levels are in color.")


@figure("t5-lext-opening", size=(FULL, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.1, 12.2, -3.45, 0.95)
    c.label((-0.75, 0.68), "v", pos="center", size="footnotesize", color="muted")
    c.label((1.9, 0.68), r"\mathbb{Q}_2", pos="center", size="small")
    c.label((8.2, 0.68), r"\mathbb{Q}_2(\sqrt2)", pos="center", size="small")
    for v, names in SMALL.items():
        c.segment((0, -v), (3.8, -v), color="ink", width=1.1)
        c.segment((3.8, -v), (5.0, -v), color="light", width=0.6)
        c.label((1.9, -v - 0.03), names, pos="above", size="footnotesize")
    for v, names, _ in LARGE:
        new = v in NAMES
        y = -float(v)
        c.segment((5.0, y), (11.4, y), color="accent" if new else "ink", width=1.1)
        c.label((8.2, y - 0.03), names, pos="above", size="scriptsize")
        c.label((11.6, y), NAMES.get(v, str(v)), pos="right", size="scriptsize", color="accent" if new else "muted")
        if not new:
            c.label((-0.2, y), str(v), pos="left", size="scriptsize", color="muted")
