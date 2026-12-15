"""S10, Chapter 4, fig:isb-take-negative. 2 - (-3) with counters: (a) the number 2 shown as 5 positive and 3
negative counters, (b) the 3 negative counters taken away leave 5 positive counters, so 2 - (-3) = 5."""

from mhb.figlib import FULL, figure
from s10kit_isb import group, tag

S = 0.5


@figure("s10-isb-take-negative", size=(FULL, 1.3), alt="Two groups of counters. The first has 5 positive counters over 3 negative counters. The second is the same group with the 3 negative counters crossed out, so 5 positive counters are left.")
def take_negative(c):
    v = group(c, 5, 3, at=(0, 0), step=S)
    assert v == 2
    tag(c, (-0.35, -0.25), "(a)")
    w = group(c, 5, 3, at=(3.3, 0), step=S, take_neg=3)
    assert w == 2 - (-3) == 5
    tag(c, (2.95, -0.25), "(b)")
