"""P4, Chapter 10, fig:bmc-dyadic. The chain between two dyadic times.

Four rows, one for each grid D_3, ..., D_6. The points s_n and t_n are s = 15/64 and t = 21/64 rounded down to
multiples of 2^-n. The program checks that s_3 and t_3 are neighbours, that each s_{n+1} - s_n is 0 or 2^-(n+1), and
the same for t.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

S, T = F(15, 64), F(21, 64)
LEVELS = (3, 4, 5, 6)


def down(x, n):
    return F(x.numerator * 2 ** n // x.denominator, 2 ** n)


SN, TN = [down(S, n) for n in LEVELS], [down(T, n) for n in LEVELS]
assert TN[0] - SN[0] == F(1, 8) and SN[-1] == S and TN[-1] == T
assert SN == [F(8, 64), F(12, 64), F(14, 64), F(15, 64)] and TN == [F(16, 64), F(20, 64), F(20, 64), F(21, 64)]
for row in (SN, TN):
    for i, n in enumerate(LEVELS[:-1]):
        assert row[i + 1] - row[i] in (0, F(1, 2 ** (n + 1)))

ALT = ("Four horizontal lines with tick marks, one for each dyadic grid from the level 3 at the top to the level 6 at "
       "the bottom, with finer ticks further down. A thick segment on the top line joins the times one eighth and one "
       "quarter. From its left end a chain goes down through 12, 14 and 15 sixty-fourths to s. From its right end a "
       "chain goes down through 20 and 20 sixty-fourths to t at 21 sixty-fourths.")


@figure("p4-bmc-dyadic", size=(FULL, 1.9), aspect="auto", alt=ALT)
def dyadic(c):
    lo, hi = F(6, 64), F(24, 64)
    X = lambda x: float(64 * x)
    for i, n in enumerate(LEVELS):
        y = 3 - i
        c.path([(X(lo), y), (X(hi), y)], color="light", width=0.6)
        k = -(-lo.numerator * 2 ** n // lo.denominator)
        while F(k, 2 ** n) <= hi:
            x = X(F(k, 2 ** n))
            c.path([(x, y - 0.09), (x, y + 0.09)], color="muted", width=0.5)
            k += 1
        c.label((X(lo) - 0.2, y), f"D_{n}", pos="left", size="footnotesize")
    c.path([(X(SN[0]), 3), (X(TN[0]), 3)], color="ink", width=1.6)
    for row, col in ((SN, "series1"), (TN, "series2")):
        c.path([(X(x), 3 - i) for i, x in enumerate(row)], color=col, width=1.0)
        for i, x in enumerate(row):
            c.point((X(x), 3 - i), color=col, r=1.9)
    c.label((X(SN[0]), 3), "s_3", pos="above", size="footnotesize", color="series1")
    c.label((X(TN[0]), 3), "t_3", pos="above", size="footnotesize", color="series2")
    c.label((X(S), 0), r"s = s_6 = \frac{15}{64}", pos="below", size="footnotesize", color="series1")
    c.label((X(T), 0), r"t = t_6 = \frac{21}{64}", pos="below", size="footnotesize", color="series2")
