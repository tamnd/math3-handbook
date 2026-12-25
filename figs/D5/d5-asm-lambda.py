"""D5, Chapter 11, fig:asm-lambda. The numbers lambda_s of a Steiner system S(5, 8, 24).

The program computes lambda_s = C(24 - s, 5 - s) / C(8 - s, 5 - s) and checks the step from one number to the next.
"""

from fractions import Fraction
from math import comb

from mhb.figlib import FULL, figure, tint

LAMBDA = [Fraction(comb(24 - s, 5 - s), comb(8 - s, 5 - s)) for s in range(6)]
assert LAMBDA == [759, 253, 77, 21, 5, 1]
assert all(LAMBDA[s + 1] == LAMBDA[s] * Fraction(8 - s, 24 - s) for s in range(5))

ALT = ("Six boxes in a row for s = 0, 1, 2, 3, 4, 5 with the numbers 759, 253, 77, 21, 5 and 1. Above each box are five small "
       "circles, and s of them are filled. The arrows between the boxes have the factors 8/24, 7/23, 6/22, 5/21 and 4/20.")


@figure("d5-asm-lambda", size=(FULL, 1.35), aspect="equal", alt=ALT)
def chain(c):
    for s, x in enumerate(LAMBDA):
        u = 2.1 * s
        c.polygon([(u, 0), (u + 1.15, 0), (u + 1.15, 0.8), (u, 0.8)], color="ink", width=0.8, fill=tint("accent", 0.8))
        c.label((u + 0.575, 0.4), str(x), pos="center", size="normalsize", gap=0)
        c.label((u + 0.575, -0.08), rf"\lambda_{s}", pos="below", size="footnotesize")
        for i in range(5):
            c.circle((u + 0.175 + 0.2 * i, 1.08), 0.07, color="ink", width=0.6, fill="ink" if i < s else "white")
        if s < 5:
            c.arrow((u + 1.22, 0.4), (u + 2.03, 0.4), color="muted", width=0.7)
            c.label((u + 1.6, 0.46), rf"\frac{{{8 - s}}}{{{24 - s}}}", pos="above", size="footnotesize", gap=2)
