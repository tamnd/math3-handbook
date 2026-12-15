"""S10, Chapter 5, fig:imu-counters. 3 x (-4) with counters: three groups of 4 negative counters make 12 negative
counters, so 3 x (-4) = -12."""

from mhb.figlib import FULL, figure
from _s10 import counters

N, B = 3, 4
S, R = 0.45, 0.17


@figure("s10-imu-counters", size=(FULL, 1.6), alt="Three dashed boxes side by side, each with 4 negative counters in two rows of 2. A brace under the three boxes is marked 12 negative counters.")
def counter_groups(c):
    total = 0
    for g in range(N):
        x0 = g * 1.6
        pts = counters(c, [-1] * B, at=(x0, 0), step=S, cols=2, r=R)
        total += len(pts)
        c.rounded_rect(x0 - 0.32, -S - 0.32, x0 + S + 0.32, 0.32, r=0.12, color="muted", width=0.6, dash="dashed")
    assert total == N * B == 12
    c.brace(((N - 1) * 1.6 + S + 0.32, -S - 0.45), (-0.32, -S - 0.45), r"\text{12 negative counters: } -12",
            size="footnotesize")
