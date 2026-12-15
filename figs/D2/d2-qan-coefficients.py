"""D2, Chapter 4, fig:qan-coefficients. The coefficients of the Gaussian binomial coefficient [8 4]_q.

Bar i has the height of the coefficient of q^i, the number of partitions of i into at most 4 parts of size at most 4.
The method: the program counts these partitions directly, checks the sum 70 = binom(8, 4), the symmetry, and that the
sequence rises to the middle and then falls.
"""

from itertools import combinations_with_replacement

from mhb.figlib import FULL, figure, style, tint

COEF = [0] * 17
for parts in combinations_with_replacement(range(5), 4):
    COEF[sum(parts)] += 1
assert COEF == [1, 1, 2, 3, 5, 5, 7, 7, 8, 7, 7, 5, 5, 3, 2, 1, 1]
assert sum(COEF) == 70 and COEF == COEF[::-1]
assert all(COEF[i] <= COEF[i + 1] for i in range(8))

ALT = ("A bar chart with 17 bars for the powers q^0 to q^16. The heights are 1, 1, 2, 3, 5, 5, 7, 7, 8, 7, 7, 5, 5, "
       "3, 2, 1, 1: they rise to 8 at q^8 and fall again in mirror order.")

H = 0.22


@figure("d2-qan-coefficients", size=(FULL, 1.7), alt=ALT)
def coefficients(c):
    for i, a in enumerate(COEF):
        c.polygon([(i - 0.35, 0), (i + 0.35, 0), (i + 0.35, a * H), (i - 0.35, a * H)], fill=tint("accent", 0.55),
                  color="accent", width=style.CTRL)
        c.label((i, a * H), str(a), pos="above", size="scriptsize")
        if i % 2 == 0:
            c.label((i, 0), rf"q^{{{i}}}", pos="below", size="scriptsize", color="muted")
    c.segment((-0.6, 0), (16.6, 0), color="ink", width=style.AXIS)
