"""N10, Chapter 10, fig:chao-separated. A (3, 1/4)-separated set of the doubling map D(x) = 2x mod 1 on the circle
R/Z.

Row i, for i = 0, 1, 2, is the circle cut open at 0 and shows the points D^i(j/16) for j = 0, ..., 15. In row 0
they are sixteen points 1/16 apart; doubling folds them onto eight points and then four, so the rows grow sparser,
but two of the points never land together in all three rows at once. The pair 0 and 1/16 is drawn in the accent:
their distance doubles from 1/16 to 1/8 to 1/4, and in row 2 it reaches epsilon = 1/4, the bracket. The program
checks by exact fractions that every pair j/16, k/16 with j != k is at distance at least 1/4 in some row, so that
the sixteen points form a (3, 1/4)-separated set, and that the bound fails with two rows only.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure


def dist(a, b):
    d = (a - b) % 1
    return min(d, 1 - d)


def D(x, i):
    return (x * 2 ** i) % 1


PTS = [Fraction(j, 16) for j in range(16)]
EPS = Fraction(1, 4)
assert all(any(dist(D(p, i), D(q, i)) >= EPS for i in range(3)) for p in PTS for q in PTS if p != q)
assert not all(any(dist(D(p, i), D(q, i)) >= EPS for i in range(2)) for p in PTS for q in PTS if p != q)
assert [dist(D(PTS[0], i), D(PTS[1], i)) for i in range(3)] == [Fraction(1, 16), Fraction(1, 8), EPS]
GAP = 0.32      # the distance between rows

ALT = ("Three horizontal segments from 0 to 1, one above the other, labelled i = 0, 1, 2. The top one carries sixteen "
       "evenly spaced dots, the middle one eight and the bottom one four. Two dots in the accent, at 0 and 1/16 in "
       "the top row, move to 0 and 1/8 in the middle row and to 0 and 1/4 in the bottom row, where a bracket marks "
       "the length 1/4.")


@figure("n10-chao-separated", size=(WIDE, 1.5), aspect="auto", alt=ALT)
def separated(c):
    c.view(-0.2, 1.08, -2 * GAP - 0.2, 0.12)
    for i in range(3):
        y = -i * GAP
        c.segment((0, y), (1, y), color="muted")
        c.tick((0, y), (0, 1), length=4)
        c.tick((1, y), (0, 1), length=4)
        c.label((0, y), f"i={i}", pos="left", gap=8, size="small", math=True)
        for x in sorted({D(p, i) for p in PTS}):
            c.point((float(x), y), color="ink", r=1.4)
        for p in PTS[:2]:
            c.point((float(D(p, i)), y), color="accent", r=2.0)
    c.brace((0.25, -2 * GAP - 0.04), (0, -2 * GAP - 0.04), r"\varepsilon = 1/4", size="small")
    c.label((0, 0), "0", pos="above", size="footnotesize", gap=3)
    c.label((1, 0), "1", pos="above", size="footnotesize", gap=3)
