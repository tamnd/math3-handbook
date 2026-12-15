"""S13, Chapter 7, fig:prb-two-dice. (a) The 36 pairs of two dice with their sums; the six pairs with the sum 7 are
shaded. (b) The number of pairs for each sum from 2 to 12."""

from collections import Counter

from mhb.figlib import FULL, figure
from _s13 import histogram, plane
from _s13p import dice_grid

WAYS = Counter(a + b for a in range(1, 7) for b in range(1, 7))


@figure("s13-prb-two-dice", size=(FULL, 2.4), alt="(a) A table with the first die from 1 to 6 down the left and the second die from 1 to 6 across the top. Each cell holds the sum of the two dice. The six cells with the sum 7 run along a diagonal and are shaded. (b) A bar graph of the number of ways for each sum: 1 for 2, 2 for 3, 3 for 4, 4 for 5, 5 for 6, 6 for 7, then down again to 1 for 12.")
def two_dice(c):
    assert sum(WAYS.values()) == 36 and WAYS[7] == 6 and WAYS[2] == WAYS[12] == 1
    n = dice_grid(c, lambda a, b: str(a + b), at=(0.0, 1.1), w=0.36, h=0.3, shade=lambda a, b: a + b == 7)
    assert n == 6
    c.text((1.26, -1.1), "(a) 36 pairs", pos="below", size="footnotesize")
    P = plane(c, 1, 13, 0, 6, ux=0.22, uy=0.3, xstep=1, ystep=1, xevery=1, yevery=1, names=("sum", "ways"),
              grid=False, numbers=False, at=(2.9, -0.9))
    for k in range(2, 13):
        c.label(P((k, 0)), str(k), pos="below", size="scriptsize", gap=2)
    for k in range(1, 7):
        c.label(P((1, k)), str(k), pos="left", size="scriptsize", gap=2)
    total = histogram(c, P, [k + 0.5 for k in range(1, 13)], [WAYS[k] for k in range(2, 13)], k=0.75)
    assert total == 36
    c.text(P((7, -0.73)), "(b) ways for each sum", pos="below", size="footnotesize")
