"""D12, Chapter 2, fig:srt-median-of-medians. The groups of five and the keys on each side of the median of medians.

Forty-five keys are split into nine groups of five. Each group is a column, sorted upward, so its median is in the
middle row. The columns are drawn in the order of their medians, so the median of medians x is the middle of the
middle column. The keys in the lower left box are at most x, and the keys in the upper right box are at least x:
each of these boxes holds 3 * 5 = 15 keys, at least 3n/10 - 6 for n = 45. The method: the program draws 45 distinct
random keys (seed 5), forms the groups, and checks that every key in the lower left box is at most x and every key in
the upper right box is at least x, and that the true rank of x is between 15 and 31.
"""

import random

from mhb.figlib import FULL, figure, style, tint

rnd = random.Random(5)
KEYS = rnd.sample(range(100, 1000), 45)
GROUPS = [sorted(KEYS[5 * g:5 * g + 5]) for g in range(9)]
GROUPS.sort(key=lambda g: g[2])
X = GROUPS[4][2]
LOW = [GROUPS[g][r] for g in range(5) for r in range(3)]
HIGH = [GROUPS[g][r] for g in range(4, 9) for r in range(2, 5)]
assert len(LOW) == len(HIGH) == 15 >= 3 * 45 / 10 - 6
assert all(v <= X for v in LOW) and all(v >= X for v in HIGH)
RANK = sorted(KEYS).index(X) + 1
assert 15 <= RANK <= 31

ALT = ("Nine columns of five dots, each column sorted upward, and the columns ordered by their middle dots. The "
       "middle dot of the middle column is ringed and marked x. A shaded box covers the lower three dots of the five "
       "left columns, marked at most x; another shaded box covers the upper three dots of the five right columns, "
       "marked at least x. One arrow at the right side points upward, to larger keys.")

D = 0.42


@figure("d12-srt-median-of-medians", size=(FULL * 0.7, 2.3), alt=ALT)
def mom(c):
    c.rounded_rect(-0.18, -0.18, 4 * D + 0.18, 2 * D + 0.18, 0.08, color="accent", width=style.CTRL,
                   fill=tint("accent", 0.8))
    c.rounded_rect(4 * D - 0.14, 2 * D - 0.14, 8 * D + 0.18, 4 * D + 0.18, 0.08, color="accent", width=style.CTRL,
                   fill=tint("accent", 0.9))
    for g in range(9):
        for r in range(5):
            p = (g * D, r * D)
            if (g, r) == (4, 2):
                c.circle(p, 0.09, color="ink", width=style.CTRL, fill="white")
            c.point(p, color="ink", r=1.6)
    c.label((4 * D, 2 * D), "x", pos="above right", size="footnotesize", gap=4)
    c.label((-0.25, D), r"\le x", pos="left", size="footnotesize", color="accent")
    c.label((8 * D + 0.25, 3 * D), r"\ge x", pos="right", size="footnotesize", color="accent")
    c.arrow((9 * D + 0.25, 0), (9 * D + 0.25, 4 * D), color="muted", width=style.CTRL)
    c.label((9 * D + 0.25, 2 * D), r"\text{larger}", pos="right", size="footnotesize", color="muted")
    c.label((4 * D, -0.25), r"\text{groups ordered by their medians}", pos="below", size="footnotesize",
            color="muted")
