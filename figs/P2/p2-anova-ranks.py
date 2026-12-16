"""P2, Chapter 11, fig:anova-ranks (07-anova-assumptions.md). Lan's harvests and their midranks.

The data are LAN (anovakit). The program checks the mean ranks 4.7, 14.3, 7.0 and 16.0 and the Kruskal-Wallis
statistic H = 12.94 of the midranks.
"""

import numpy as np
from anovakit import LAN, midranks

from mhb.figlib import FULL, figure, style

NAMES = list(LAN)
Y = np.concatenate([LAN[g] for g in NAMES])
R = midranks(Y).reshape(4, 5)
MR = R.mean(axis=1)
H = 12 / (20 * 21) * (5 * (MR - 10.5) ** 2).sum()
assert np.allclose(MR, [4.7, 14.3, 7.0, 16.0]) and abs(H - 12.94) < 5e-3
ALT = ("Two panels by fertilizer A to D. Left: the harvests from 19 to 29 kg with bars at the means 21, 25, 22 and 26 "
       "and a dashed line at 23.5. Right: the midranks from 1 to 20 with bars at the mean ranks 4.7, 14.3, 7 and 16 "
       "and a dashed line at 10.5. The two panels have the same pattern.")


def dots(p, rows, means, centre, lo, hi, ticks, ylabel):
    p.axes(0.4, 4.7, lo, hi, xlabel="", ylabel=ylabel, xticks=[], yticks=ticks, origin=(0.4, lo), zero="", over=0.3)
    p.segment((0.5, centre), (4.5, centre), color="muted", width=style.CTRL, dash="dashed")
    for i, g in enumerate(NAMES):
        vals = list(rows[i])
        for k, v in enumerate(vals):
            p.point((i + 1 + 0.09 * vals[:k].count(v), v), color="ink", r=1.3)
        p.segment((i + 0.72, means[i]), (i + 1.28, means[i]), color="accent", width=style.CURVE)
        p.label((i + 1, lo), rf"\text{{{g}}}", pos="below", size="scriptsize")


@figure("p2-anova-ranks", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def ranks(a, b):
    dots(a, [LAN[g] for g in NAMES], [np.mean(LAN[g]) for g in NAMES], 23.5, 18, 30, [20, 24, 28], r"\text{kg}")
    a.caption = "harvests"
    dots(b, R, MR, 10.5, 0, 21, [5, 10, 15, 20], r"\text{rank}")
    b.caption = "midranks"
