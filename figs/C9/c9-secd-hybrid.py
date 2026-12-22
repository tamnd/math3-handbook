"""C9, Chapter 1, fig:secd-hybrid. A chain of three hybrids with the advantage split among the steps.

H_i is the law of three independent bits of which the first i have P(1) = 0.6 and the others are fair. The
distinguisher says 1 on two ones or more. The program computes the probability of the output 1 in exact fractions
and asserts 0.5, 0.55, 0.6 and 0.648, with the steps 0.05, 0.05 and 0.048 that add up to 0.148.
"""

from fractions import Fraction as F
from itertools import product

from mhb.figlib import figure, style, tint


def says_one(p):
    total = F(0)
    for bits in product((0, 1), repeat=3):
        if sum(bits) >= 2:
            w = F(1)
            for x, r in zip(bits, p):
                w *= r if x else 1 - r
            total += w
    return total


Q = [says_one([F(3, 5)] * i + [F(1, 2)] * (3 - i)) for i in range(4)]
assert Q == [F(1, 2), F(11, 20), F(3, 5), F(81, 125)]
STEP = [b - a for a, b in zip(Q, Q[1:])]
assert STEP == [F(1, 20), F(1, 20), F(6, 125)] and sum(STEP) == F(37, 250)

ALT = ("Four boxes in a row, H0 to H3. Each box shows three bits; a shaded bit is biased, and box number i has i "
       "shaded bits. Under the boxes stand 0.5, 0.55, 0.6 and 0.648. The arrows between them carry the steps 0.050, "
       "0.050 and 0.048, and a brace over the row carries the whole, 0.148.")


@figure("c9-secd-hybrid", size=(5.0, 1.9), aspect="auto", alt=ALT)
def hybrid(c):
    c.view(-0.2, 20.2, -1.6, 6.0)
    for i in range(4):
        x = 5.6 * i
        for j in range(3):
            c.polygon([(x + 1.05 * j, 1), (x + 1.05 * (j + 1), 1), (x + 1.05 * (j + 1), 2.6), (x + 1.05 * j, 2.6)],
                      fill=tint("accent", 0.5) if j < i else "white", color="ink")
        c.label((x + 1.575, 2.6), f"H_{i}", pos="above", gap=3)
        c.label((x + 1.575, 1), f"{float(Q[i]):.3f}".rstrip("0"), pos="below", size="footnotesize", gap=4)
        if i < 3:
            c.arrow((x + 3.35, 1.8), (x + 5.4, 1.8), width=style.VECTOR)
            c.label((x + 4.35, 1.8), f"{float(STEP[i]):.3f}", pos="above", size="footnotesize", gap=3)
    c.brace((1.575, 4.3), (18.375, 4.3), "0.148", size="footnotesize")
