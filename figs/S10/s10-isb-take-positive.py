"""S10, Chapter 4, fig:isb-take-positive. 2 - 5 with counters: (a) the number 2 shown as 5 positive and 3 negative
counters, (b) the 5 positive counters taken away leave 3 negative counters, so 2 - 5 = -3."""

from mhb.figlib import FULL, figure
from s10kit_isb import group, tag

S = 0.5


@figure("s10-isb-take-positive", size=(FULL, 1.3), alt="Two groups of counters. The first has 5 positive counters over 3 negative counters. The second is the same group with the 5 positive counters crossed out, so 3 negative counters are left.")
def take_positive(c):
    v = group(c, 5, 3, at=(0, 0), step=S)
    assert v == 2
    tag(c, (-0.35, -0.25), "(a)")
    w = group(c, 5, 3, at=(3.3, 0), step=S, take_pos=5)
    assert w == 2 - 5 == -3
    tag(c, (2.95, -0.25), "(b)")
