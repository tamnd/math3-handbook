"""D12, Chapter 12, fig:ckl-pseudo-polynomial. Pseudo-polynomial and polynomial bounds for subset sum.

For n = 20 numbers of b bits, b = 1, ..., 40, the program plots log2 of three quantities: the steps n * 2^b of the
table of Chapter 8 (its targets are below n * 2^b), the size n * b of the input, and its square (n * b)^2. It checks
that the table is below the square of the size for b <= 11 and above it for b >= 12.
"""

import math

from mhb.figlib import FULL, figure, style

NUM = 20
BS = list(range(1, 41))
TABLE = [(b, math.log2(NUM * 2 ** b)) for b in BS]
SIZE = [(b, math.log2(NUM * b)) for b in BS]
SQUARE = [(b, math.log2((NUM * b) ** 2)) for b in BS]
cross = [b for b in BS if NUM * 2 ** b > (NUM * b) ** 2]
assert all(NUM * 2 ** b <= (NUM * b) ** 2 for b in range(1, 12)) and cross == list(range(12, 41))

ALT = ("A plot against the number of bits b from 1 to 40, with a logarithmic vertical axis from 2^0 to 2^50. The "
       "steps n 2^b of the subset sum table, for n = 20, rise on a straight line to about 2^44. The size n b of the "
       "input stays between 2^4 and 2^10, and its square between 2^9 and 2^20. The table passes the square of the "
       "size at b = 12.")

SX, SY = 0.11, 0.05


def P(b, y):
    return (b * SX, y * SY)


@figure("d12-ckl-pseudo-polynomial", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def pseudo(c):
    c.axes(0, 40 * SX, 0, 50 * SY, xlabel="b", ylabel="", xticks=[b * SX for b in range(0, 41, 10)],
           xticklabels=[str(b) for b in range(0, 41, 10)], yticks=[e * SY for e in range(0, 51, 10)],
           yticklabels=[f"2^{{{e}}}" for e in range(0, 51, 10)], grid=True, zero="")
    c.curve([P(b, y) for b, y in TABLE], color="accent", width=style.CURVE)
    c.curve([P(b, y) for b, y in SIZE], color="ink", width=style.CTRL)
    c.curve([P(b, y) for b, y in SQUARE], color="ink", width=style.CTRL, dash="dashed")
    c.label(P(*TABLE[-1]), r"n\,2^b", pos="below right", size="footnotesize", color="accent", gap=4)
    c.label(P(*SIZE[-1]), r"nb", pos="above left", size="footnotesize")
    c.label(P(*SQUARE[-1]), r"(nb)^2", pos="above left", size="footnotesize")
    c.text(P(0, 53), "steps", pos="right", size="footnotesize")
