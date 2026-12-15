"""D11, Chapter 5, fig:php-opening. The 1023 nonempty subsets of ten two-digit numbers, sorted by their sums.

The ten numbers are 12, 23, 31, 38, 45, 57, 64, 71, 86, 99. Above each possible sum stands a bar whose height is the
number of subsets with that sum. The method: the program forms all 1023 nonempty subsets, counts them by sum, and
checks that the counts add up to 1023, that the sums lie between 12 and 526, that only 354 values occur, and that
249 of them are taken by two or more subsets. The axis runs to 945, the largest sum of ten two-digit numbers.
"""

from collections import Counter

from mhb.figlib import FULL, figure, tint

NUMS = [12, 23, 31, 38, 45, 57, 64, 71, 86, 99]
COUNT = Counter(sum(x for i, x in enumerate(NUMS) if m >> i & 1) for m in range(1, 1 << 10))
assert sum(COUNT.values()) == 1023
assert min(COUNT) == 12 and max(COUNT) == sum(NUMS) == 526
assert len(COUNT) == 354 and sum(1 for v in COUNT.values() if v >= 2) == 249 and max(COUNT.values()) == 8
assert sum(range(90, 100)) == 945

SX, SY = 5.0 / 945, 0.18
ALT = ("A bar chart over a horizontal axis from 0 to 945. Above each sum of a subset of the ten numbers stands a thin "
       "bar whose height counts the subsets with that sum. The bars fill the part of the axis up to 526 and reach "
       "height 8. Most bars are taller than 1, and those are drawn in the accent colour. The axis beyond 526 is "
       "empty.")


@figure("d11-php-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    for s, k in COUNT.items():
        x = s * SX
        c.segment((x, 0), (x, k * SY), color="accent" if k >= 2 else tint("ink", 0.45), width=0.55)
    c.segment((0, 0), (945 * SX, 0), color="ink", width=0.5)
    for t in (0, 100, 200, 300, 400, 500, 600, 700, 800, 945):
        c.tick((t * SX, 0), direction=(1, 0))
        c.label((t * SX, 0), str(t), pos="below", size="scriptsize")
    for k in (2, 4, 6, 8):
        c.segment((-0.06, k * SY), (0, k * SY), color="ink", width=0.5)
        c.label((-0.06, k * SY), str(k), pos="left", size="scriptsize")
    c.segment((0, 0), (0, 8.4 * SY), color="ink", width=0.5)
    c.text((700 * SX, 6.4 * SY), "1023 subsets", size="footnotesize")
    c.text((700 * SX, 5.4 * SY), "354 different sums", size="footnotesize")
