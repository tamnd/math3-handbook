"""S10, Chapter 6, fig:idv-share. (-12) / 3 with counters: 12 negative counters shared into 3 equal groups give 4
negative counters in each group, so (-12) / 3 = -4."""

from mhb.figlib import FULL, figure
from _s10 import counters

TOTAL, GROUPS = 12, 3
S, R = 0.45, 0.17


@figure("s10-idv-share", size=(FULL, 1.6), alt="Three dashed boxes side by side, each with 4 negative counters in two rows of 2. A brace over the three boxes is marked 12 negative counters shared in 3 groups.")
def share(c):
    each = TOTAL // GROUPS
    assert each * GROUPS == TOTAL
    for g in range(GROUPS):
        x0 = g * 1.6
        counters(c, [-1] * each, at=(x0, 0), step=S, cols=2, r=R)
        c.rounded_rect(x0 - 0.32, -S - 0.32, x0 + S + 0.32, 0.32, r=0.12, color="muted", width=0.6, dash="dashed")
    c.brace((-0.32, 0.45), ((GROUPS - 1) * 1.6 + S + 0.32, 0.45), r"\text{12 negative counters in 3 equal groups}",
            size="footnotesize")
