"""N3, Chapter 4, fig:cpt-cantor-steps.

The first five stages C_0, ..., C_4 of the Cantor set. C_0 = [0, 1], and C_(n+1) is what is left of C_n when the open
middle third of each of its intervals is removed. C_n has 2^n intervals of length 3^(-n), with total length
(2/3)^n.

The method: exact fractions; the program checks the number of intervals and their total length at each stage.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

ST = [[(Fraction(0), Fraction(1))]]
for n in range(4):
    nxt = []
    for a, b in ST[-1]:
        t = (b - a) / 3
        nxt += [(a, a + t), (b - t, b)]
    ST.append(nxt)
for n, s in enumerate(ST):
    assert len(s) == 2 ** n and sum(b - a for a, b in s) == Fraction(2, 3) ** n
ALT = ("Five rows of thick segments, one below the other. The top row C0 is one segment from 0 to 1. The row C1 "
       "keeps the left and right thirds. Each later row keeps the outer thirds of each segment of the row above, "
       "so C4 has 16 short segments grouped in pairs.")


@figure("n3-cpt-cantor-steps", size=(FULL, 1.6), alt=ALT)
def steps(c):
    c.view(-0.14, 1.05, -0.47, 0.05)
    for n, s in enumerate(ST):
        y = -0.1 * n
        for a, b in s:
            c.segment((float(a), y), (float(b), y), color="accent", width=2.6)
        c.label((0, y), f"C_{n}", pos="left", size="footnotesize", gap=6)
    c.label((0, 0), "0", pos="above", size="scriptsize", gap=3)
    c.label((1, 0), "1", pos="above", size="scriptsize", gap=3)
    c.label((1 / 3, 0), r"\tfrac13", pos="above", size="scriptsize", gap=3)
    c.label((2 / 3, 0), r"\tfrac23", pos="above", size="scriptsize", gap=3)
