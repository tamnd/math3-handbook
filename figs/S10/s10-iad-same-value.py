"""S10, Chapter 3, fig:iad-same-value. Three groups of counters with the same value 2: (a) 2 positive counters;
(b) 3 positive and 1 negative; (c) 5 positive and 3 negative. Adding zero pairs does not change the value."""

from mhb.figlib import FULL, figure
from _s10 import zero_pairs

GROUPS = [(2, 0), (3, 1), (5, 3)]


@figure("s10-iad-same-value", size=(FULL, 1.5), panels=3, ratios=(0.7, 1, 1.5), share=True, alt="Three groups of counters, each worth 2: two positive counters; three positive and one negative; five positive and three negative. The matched pairs are in dashed loops.")
def same(*panels):
    for c, (p, n) in zip(panels, GROUPS):
        assert zero_pairs(c, p, n, at=(0, 0.3)) == 2
        c.caption = f"{p} positive, {n} negative"
