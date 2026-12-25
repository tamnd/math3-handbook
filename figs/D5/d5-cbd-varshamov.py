"""D5, Chapter 4, fig:cbd-varshamov. The columns of a check matrix, each outside the spans of d - 2 earlier columns.

Here q = 2, r = 4 and d = 4, so a new column must not be 0, an earlier column, or a sum of two earlier columns. The
program runs the search of alg:cbd-varshamov: it takes 1000, 0100, 0010, 0001 and then the least free column. The
picture is the state after 5 columns. There are 1 + 5 + C(5, 2) = 16 combinations of at most two columns, and some
coincide, so that they block only 13 of the 16 columns. The program checks this, and that the search ends with 8
columns, a check matrix of an [8, 4, 4] code.
"""

from functools import reduce
from itertools import combinations
from operator import xor

from mhb.figlib import FULL, figure, tint

CHOSEN = [1, 2, 4, 8]


def blocked(cols):
    return {0} | set(cols) | {a ^ b for a, b in combinations(cols, 2)}


def step(cols):
    free = [x for x in range(16) if x not in blocked(cols)]
    return cols + free[:1]


FIVE = step(CHOSEN)
assert FIVE == [1, 2, 4, 8, 7]
cols = FIVE
while step(cols) != cols:
    cols = step(cols)
assert cols == [1, 2, 4, 8, 7, 11, 13, 14]
WORDS = [w for w in range(1, 256) if not reduce(xor, (cols[j] for j in range(8) if w >> j & 1), 0)]
assert len(WORDS) == 15 and min(w.bit_count() for w in WORDS) == 4
BLOCK = blocked(FIVE)
FREE = [x for x in range(16) if x not in BLOCK]
assert FREE == [11, 13, 14]


def name(x):
    return "".join(str(x >> i & 1) for i in range(4))


ALT = ("Sixteen cells in two rows of eight, one for each binary column with 4 entries. Five cells with a thick frame "
       "and the names h1 to h5 are the columns 1000, 0100, 0010, 0001 and 1110. Eight more cells are gray: the zero "
       "column and seven sums of two chosen columns. The three white cells 1101, 1011 and 0111 are free.")


@figure("d5-cbd-varshamov", size=(FULL, 1.75), alt=ALT)
def varshamov(c):
    for x in range(16):
        u, v = 1.5 * (x % 8), -1.75 * (x // 8)
        chosen = x in FIVE
        fill = tint("accent", 0.6) if chosen else tint("muted", 0.75) if x in BLOCK else "white"
        c.polygon([(u, v), (u + 1.35, v), (u + 1.35, v + 1), (u, v + 1)], color="ink" if chosen else "muted",
                  width=1.3 if chosen else 0.5, fill=fill)
        c.label((u + 0.675, v + 0.5), name(x), pos="center", size="footnotesize", gap=0)
        if chosen:
            c.label((u + 0.675, v), f"h_{FIVE.index(x) + 1}", pos="below", size="scriptsize", color="accent")
        elif x not in BLOCK:
            c.text((u + 0.675, v), "free", pos="below", size="scriptsize")
