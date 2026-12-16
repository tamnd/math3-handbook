"""P2, Chapter 11, fig:anova-opening (index.md). Lan's harvests by fertilizer, with the means and one deviation split.

The data are LAN (anovakit). The program checks the group means 21, 25, 22, 26 and the grand mean 23.5, and the split
29 - 23.5 = 5.5 = 2.5 + 3 of the marked plot of group D into its parts between and within the groups.
"""

import numpy as np
from anovakit import LAN

from mhb.figlib import FULL, figure, style

NAMES = list(LAN)
MEANS = [np.mean(LAN[g]) for g in NAMES]
GM = np.mean(np.concatenate([LAN[g] for g in NAMES]))
assert MEANS == [21, 25, 22, 26] and GM == 23.5
assert (29 - GM, MEANS[3] - GM, 29 - MEANS[3]) == (5.5, 2.5, 3)

ALT = ("A dot plot of 20 harvests in four columns A, B, C and D, between 19 and 29 kg. A short bar marks each group "
       "mean: 21, 25, 22 and 26. A dashed line marks the grand mean 23.5. For the top plot of D, at 29, two braces "
       "split its distance to the grand mean into 2.5 from the grand mean to the group mean and 3 from the group "
       "mean to the plot.")


def jitter(values):
    """Small sideways offsets for equal values."""
    out, seen = [], {}
    for v in values:
        i = seen.get(v, 0)
        seen[v] = i + 1
        out.append(0.09 * i)
    return [o - 0.045 * (values.count(v) - 1) for o, v in zip(out, values)]


@figure("p2-anova-opening", size=(FULL, 2.2), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0.3, 5.2, 18, 30, xlabel="", ylabel=r"\text{kg}", xticks=[], yticks=[20, 22, 24, 26, 28],
           origin=(0.3, 18), zero="")
    c.segment((0.4, GM), (5.0, GM), color="muted", width=style.CTRL, dash="dashed")
    c.label((5.0, GM), r"\bar y = 23.5", pos="right", size="scriptsize", color="muted")
    for i, g in enumerate(NAMES):
        x = i + 1
        for dx, v in zip(jitter(LAN[g]), LAN[g]):
            c.point((x + dx, v), color="ink", r=1.5)
        c.segment((x - 0.25, MEANS[i]), (x + 0.25, MEANS[i]), color="accent", width=style.CURVE)
        c.label((x, 18), rf"\text{{{g}}}", pos="below", size="small")
    c.point((4, 29), color="accent", r=2.0)
    c.brace((4.35, MEANS[3]), (4.35, GM), label="2.5", size="scriptsize")
    c.brace((4.35, 29), (4.35, MEANS[3]), label="3", size="scriptsize")
