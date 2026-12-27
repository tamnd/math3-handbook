"""P5, Chapter 9, fig:ccth-joint. Words of 6 bits with two ones, and the pairs that differ at two places.

Rows and columns have the 15 words in the same order. The program counts the dots: 8 in each row.
"""

from itertools import combinations

from mhb.figlib import WIDE, figure

WORDS = [tuple(int(i in pair) for i in range(6)) for pair in combinations(range(6), 2)]
DOTS = [(i, j) for i, x in enumerate(WORDS) for j, y in enumerate(WORDS) if sum(a != b for a, b in zip(x, y)) == 2]
assert len(WORDS) == 15 and all(sum(i == k for i, _ in DOTS) == 8 for k in range(15))

ALT = ("A square table with 15 rows and 15 columns. Each row and each column has a word of 6 bits with two ones, from "
       "110000 to 000011. Every row and every column has 8 dots. There is no dot on the diagonal from the upper left "
       "to the lower right corner.")


@figure("p5-ccth-joint", size=(WIDE, 3.5), alt=ALT)
def joint(c):
    n = len(WORDS)
    for k in range(n + 1):
        c.segment((-0.5, k - 0.5), (n - 0.5, k - 0.5), color="light", width=0.4)
        c.segment((k - 0.5, -0.5), (k - 0.5, n - 0.5), color="light", width=0.4)
    for i, x in enumerate(WORDS):
        c.label((-0.55, n - 1 - i), "".join(map(str, x)), pos="left", size="scriptsize", gap=2)
        for k, bit in enumerate(x):
            c.label((i, n + 3.55 - 0.72 * k), str(bit), pos="center", size="scriptsize")
    for i, j in DOTS:
        c.point((j, n - 1 - i), color="accent", r=2.2)
