"""S21, Chapter 12, fig:bdi-sequences (02-bdi-formula.md).

The 16 sequences of 4 trials in columns by the number k of successes: 1, 4, 6, 4, 1 sequences. For a die with a
six as the success, column k has the total probability C(4, k) 5^(4-k) / 1296: 625, 500, 150, 20, 1 out of 1296.
"""
from itertools import product
from math import comb

from mhb.figlib import FULL, figure, tint

COLS = {k: [] for k in range(5)}
for seq in product("SF", repeat=4):
    COLS[seq.count("S")].append("".join(seq))
assert [len(COLS[k]) for k in range(5)] == [comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1]
NUM = [comb(4, k) * 5 ** (4 - k) for k in range(5)]
assert NUM == [625, 500, 150, 20, 1] and sum(NUM) == 6**4
DX, DY, W, H = 2.0, 0.42, 1.5, 0.32


@figure("s21-bdi-sequences", size=(FULL, 2.4), alt="Five columns of boxes, headed k = 0 to k = 4. Column 0 holds FFFF. Column 1 holds the four sequences with one S, column 2 the six sequences with two S, column 3 the four sequences with three S, and column 4 holds SSSS. Under the columns are the counts 1, 4, 6, 4, 1 and the probabilities 625, 500, 150, 20 and 1 out of 1296.")
def sequences(c):
    for k in range(5):
        x = k * DX
        c.label((x, 0.45), f"k = {k}", pos="center", size="small")
        for i, s in enumerate(sorted(COLS[k], reverse=True)):
            y = -i * DY
            c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.06, color="accent",
                           fill=tint("accent", 0.85 - 0.12 * k))
            c.label((x, y), "\\mathtt{" + s + "}", pos="center", size="small")
        c.label((x, -5 * DY - 0.6), f"\\binom{{4}}{{{k}}} = {comb(4, k)}", pos="center", size="small")
        c.label((x, -5 * DY - 1.15), f"\\tfrac{{{NUM[k]}}}{{1296}}", pos="center", size="small")
