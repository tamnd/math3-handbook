"""S10, Chapter 3, fig:iad-counters-sum. The sum -7 + 4 with counters: 7 negative counters and 4 positive counters.
Four zero pairs make 0, and 3 negative counters are left, so -7 + 4 = -3."""

from mhb.figlib import FULL, figure
from _s10 import zero_pairs

NEG, POS = 7, 4


@figure("s10-iad-counters-sum", size=(FULL, 1.6), alt="Four positive counters on top of seven negative counters. Four dashed loops each hold one positive and one negative counter. Three negative counters are left outside the loops.")
def counters_sum(c):
    v = zero_pairs(c, POS, NEG, at=(0, 0))
    assert v == -3
    c.brace((6 * 0.62 + 0.3, -0.62 - 0.42), (4 * 0.62 - 0.3, -0.62 - 0.42), r"\text{3 negative counters left}",
            size="footnotesize")
    c.brace((-0.3, 0.42), (3 * 0.62 + 0.3, 0.42), r"\text{4 zero pairs}", size="footnotesize")
