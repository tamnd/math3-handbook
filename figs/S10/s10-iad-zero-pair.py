"""S10, Chapter 3, fig:iad-zero-pair. Counters: (a) a positive counter is 1, a negative counter is -1; (b) a zero
pair, one of each, is 0; (c) three zero pairs are still 0."""

from mhb.figlib import FULL, figure
from _s10 import counter, zero_pairs


@figure("s10-iad-zero-pair", size=(FULL, 1.6), panels=3, ratios=(1, 0.8, 1.4), share=True, alt="Counters. A filled counter with a plus is 1 and a ring with a minus is -1. A positive and a negative counter in a dashed loop make a zero pair. Three such pairs together are also 0.")
def zero(a, b, c3):
    counter(a, (0, 0), +1)
    counter(a, (1.4, 0), -1)
    a.label((0, -0.3), "1", pos="below", size="small", gap=2)
    a.label((1.4, -0.3), "-1", pos="below", size="small", gap=2)
    a.caption = "one counter each"
    v = zero_pairs(b, 1, 1, at=(0, 0.3))
    assert v == 0
    b.label((0, -0.62), "0", pos="below", size="small", gap=6)
    b.caption = "a zero pair"
    v = zero_pairs(c3, 3, 3, at=(0, 0.3))
    assert v == 0
    c3.label((0.62, -0.62), "0", pos="below", size="small", gap=6)
    c3.caption = "three zero pairs"
