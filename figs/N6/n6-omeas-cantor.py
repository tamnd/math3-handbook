"""N6, Chapter 3, fig:omeas-cantor. The stages of the Cantor set and the lengths that are removed.

Row n shows the stage C_n of the Cantor set, the union of 2^n closed intervals of length 3^(-n), for n = 0, ..., 4.
The light dashed pieces in row n are the 2^(n-1) open middle thirds that were removed to get C_n, of total length
2^(n-1) / 3^n. On the right, the removed lengths 1/3, 2/9, 4/27, 8/81 are written next to their rows. Their sum over
all n is a geometric series with the sum 1, so the Cantor set has measure 1 - 1 = 0.

The program builds the stages in exact fractions and checks the counts, the lengths and the partial sums.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

STAGES = [[(Fr(0), Fr(1))]]
GAPS = [[]]
for n in range(1, 5):
    new, gaps = [], []
    for a, b in STAGES[-1]:
        t = (b - a) / 3
        new += [(a, a + t), (b - t, b)]
        gaps.append((a + t, b - t))
    STAGES.append(new)
    GAPS.append(gaps)
for n, s in enumerate(STAGES):
    assert len(s) == 2 ** n and all(b - a == Fr(1, 3 ** n) for a, b in s)
REMOVED = [sum(b - a for a, b in g) for g in GAPS[1:]]
assert REMOVED == [Fr(2 ** (n - 1), 3 ** n) for n in range(1, 5)]
assert 1 - sum(REMOVED) == sum(b - a for a, b in STAGES[4]) == Fr(16, 81)
assert sum(Fr(2 ** (n - 1), 3 ** n) for n in range(1, 200)) > 1 - Fr(1, 10 ** 30)

ALT = ("Five rows. The top row is the interval from 0 to 1. Each row below keeps the outer thirds of each piece of "
       "the row above, so the rows have 1, 2, 4, 8 and 16 pieces. The removed middle thirds are dashed, and the "
       "numbers 1/3, 2/9, 4/27 and 8/81 on the right give their total length in each row; the whole series 1/3 + 2/9 "
       "+ 4/27 and so on has the sum 1.")


@figure("n6-omeas-cantor", size=(FULL * 0.9, 1.9), aspect="auto", alt=ALT)
def cantor(p):
    H = 0.4
    for n, s in enumerate(STAGES):
        y = -H * n
        for a, b in s:
            p.segment((float(a), y), (float(b), y), color="accent", width=2.6)
        for a, b in GAPS[n]:
            p.segment((float(a), y), (float(b), y), color="muted", width=0.6, dash="dashed")
        p.label((-0.03, y), f"C_{n}", pos="left", gap=2)
        if n:
            r = REMOVED[n - 1]
            p.label((1.06, y), rf"\tfrac{{{r.numerator}}}{{{r.denominator}}}", pos="right", size="footnotesize")
    p.label((1.06, -H * 5), r"\tfrac13 + \tfrac29 + \tfrac4{27} + \cdots = 1", pos="right", size="footnotesize")
    p.text((1.1, H * 0.9), "removed", pos="right")
    p.view(-0.15, 1.85, -H * 5.4, H * 1.2)
