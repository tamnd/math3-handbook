"""S10, Chapter 3, fig:iad-diff-signs. Two numbers with different signs, with counters: (a) 8 + (-3) = 5: three zero
pairs, five positive counters left; (b) 6 + (-9) = -3: six zero pairs, three negative counters left."""

from mhb.figlib import FULL, figure
from _s10 import zero_pairs


@figure("s10-iad-diff-signs", size=(FULL, 1.5), panels=2, ratios=(1, 1.15), share=True, alt="Counters. Eight positive and three negative counters, with three zero pairs looped and five positive counters left. Six positive and nine negative counters, with six zero pairs looped and three negative counters left.")
def diff(a, b):
    assert zero_pairs(a, 8, 3, at=(0, 0.3), step=0.5, r=0.2) == 5
    a.caption = "$8 + (-3) = 5$"
    assert zero_pairs(b, 6, 9, at=(0, 0.3), step=0.5, r=0.2) == -3
    b.caption = "$6 + (-9) = -3$"
