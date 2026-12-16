"""P2, Chapter 11, fig:anova-decomposition (02-anova-sums-of-squares.md). Each deviation split into two parts.

The data are LAN (anovakit). For each plot the bar runs from the grand mean 23.5 to the value. The dot marks the group
mean, so the bar splits into the part between the groups and the part within the group. The program checks that the
squares of the parts add to SSB = 85 and SSW = 48, and of the whole bars to SST = 133.
"""

import numpy as np
from anovakit import LAN

from mhb.figlib import FULL, figure, style

NAMES = list(LAN)
GM = 23.5
ROWS = [(g, y, np.mean(LAN[g])) for g in NAMES for y in LAN[g]]
B = np.array([m - GM for _, _, m in ROWS])
W = np.array([y - m for _, y, m in ROWS])
assert (B @ B, W @ W, (B + W) @ (B + W)) == (85, 48, 133)
ALT = ("Twenty vertical bars in four groups of five, A to D, starting from a horizontal line at the grand mean. Each "
       "bar ends at a plot's harvest. A dot on each bar marks the group mean: at -2.5 for A, 1.5 for B, -1.5 for C and "
       "2.5 for D. The part from the line to the dot is the same within a group; the part from the dot to the end "
       "varies from -3 to 3.")


@figure("p2-anova-decomposition", size=(FULL, 1.9), aspect="auto", alt=ALT)
def decomposition(c):
    c.axes(0, 24, -5, 6, xlabel="", ylabel=r"y - \bar y", xticks=[], yticks=[-4, -2, 2, 4], origin=(0, -5), zero="",
           over=0.3)
    c.segment((0, 0), (24, 0), color="muted", width=style.CTRL)
    for k, (b, w) in enumerate(zip(B, W)):
        x = 1 + k + k // 5
        c.segment((x, 0), (x, b), color="series1", width=2.4)
        c.segment((x, b), (x, b + w), color="series2", width=2.4)
        c.point((x, b), color="ink", r=1.3)
    for i, g in enumerate(NAMES):
        c.label((3 + 6 * i, -5), rf"\text{{{g}}}", pos="below", size="scriptsize")
    c.label((0.5, 5.2), r"\text{between}", pos="right", size="scriptsize", color="series1")
    c.label((0.5, 4.2), r"\text{within}", pos="right", size="scriptsize", color="series2")
