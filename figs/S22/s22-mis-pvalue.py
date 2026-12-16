"""S22, Chapter 11, fig:mis-pvalue.

Invented numbers in the style of Ioannidis (2005): 1000 tests, of which 100 study a real effect and 900 a null
hypothesis that is true. With the level 0.05 and the chance 0.8 to detect a real effect, 80 real effects and 45 true
nulls give a significant result. So 45 of the 125 significant results, 36%, come from true null hypotheses.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

N, REAL, ALPHA, POWER = 1000, 100, F(1, 20), F(4, 5)
TP = REAL * POWER
FP = (N - REAL) * ALPHA
assert TP == 80 and FP == 45 and F(FP, TP + FP) == F(36, 100)
COLS = 50


def cell(i):
    """The kind of test i: 0 real and significant, 1 real and missed, 2 null and significant, 3 null."""
    if i < TP:
        return 0
    if i < REAL:
        return 1
    if i < REAL + FP:
        return 2
    return 3


@figure("s22-mis-pvalue", size=(FULL, 1.9), alt="A grid of 1000 small squares in 20 rows of 50. The first 100 squares stand for real effects: 80 dark squares are significant and 20 are outlined. The next 45 grey squares are true null hypotheses that gave a significant result. The remaining 855 squares are pale.")
def pvalue(c):
    fills = [tint("accent", 0.2), "white", tint("ink", 0.55), tint("ink", 0.9)]
    edge = ["accent", "accent", "ink", "light"]
    for i in range(N):
        x, y = i % COLS, 19 - i // COLS
        k = cell(i)
        c.polygon([(x, y), (x + 0.8, y), (x + 0.8, y + 0.8), (x, y + 0.8)], fill=fills[k], color=edge[k],
                  width=0.3)
    names = ["real, significant: 80", "real, missed: 20", "null, significant: 45", "null, not significant: 855"]
    for k, name in enumerate(names):
        y = 18 - 3 * k
        c.polygon([(52, y), (52.8, y), (52.8, y + 0.8), (52, y + 0.8)], fill=fills[k], color=edge[k], width=0.3)
        c.text((53.2, y + 0.4), name, pos="right", size="scriptsize")
