"""P2, Chapter 11, fig:anova-contrasts (04-anova-contrasts.md). Four kinds of 95 percent intervals for Lan's six pairs.

The data are LAN (anovakit), with s^2 = 3 on 16 degrees of freedom and the standard error 1.095 of a difference.
The half widths are t_{16,0.025} se = 2.32, Bonferroni (m = 6) 3.30, Tukey q_{4,16,0.05}/sqrt 2 se = 3.13 with
q = 4.046 (from the tables), and Scheffe sqrt(3 F_{3,16,0.05}) se = 3.41. The program checks them and which
intervals contain 0.
"""

from itertools import combinations

import numpy as np
from anovakit import LAN, fupper, oneway

from mhb.figlib import FULL, figure, style

NAMES = list(LAN)
MEANS = {g: np.mean(LAN[g]) for g in NAMES}
_, SSW, _ = oneway(list(LAN.values()))
SE = np.sqrt(SSW / 16 * (2 / 5))


def tupper(alpha, nu):
    return np.sqrt(fupper(2 * alpha, 1, nu))


Q = 4.046
HALF = [tupper(0.025, 16) * SE, tupper(0.025 / 6, 16) * SE, Q / np.sqrt(2) * SE, np.sqrt(3 * fupper(0.05, 3, 16)) * SE]
assert np.allclose(HALF, [2.322, 3.295, 3.134, 3.415], atol=2e-3), HALF
PAIRS = [(b, a) for a, b in combinations(NAMES, 2)]
DIFF = [MEANS[b] - MEANS[a] for b, a in PAIRS]
assert DIFF == [4, 1, 5, -3, 1, 4]
for d in DIFF:
    assert (abs(d) > HALF[0]) == (abs(d) >= 3) and all((abs(d) > h) == (abs(d) >= 4) for h in HALF[1:])
METHODS = ["t", "Bonferroni", "Tukey", "Scheffé"]
COLORS = ["muted", "series1", "series2", "series3"]
ALT = ("Six rows, one for each pair of fertilizers, with four horizontal intervals in each row: unadjusted t, "
       "Bonferroni, Tukey and Scheffe. A vertical line marks 0. The rows B minus A, D minus A and D minus C lie right "
       "of 0 for all four methods. The row B minus C, at minus 3, misses 0 only for the unadjusted interval.")


@figure("p2-anova-contrasts", size=(FULL, 2.6), aspect="auto", alt=ALT)
def contrasts(c):
    c.axes(-7, 9.5, 0, 6.6, xlabel=r"\text{difference (kg)}", ylabel="", xticks=[-6, -3, 3, 6, 9], yticks=[],
           origin=(-7, 0), zero="")
    c.segment((0, 0), (0, 6.4), color="ink", width=style.CTRL)
    for r, ((b, a), d) in enumerate(zip(PAIRS, DIFF)):
        y = 6 - r
        c.label((-7, y), rf"\text{{{b} - {a}}}", pos="left", size="scriptsize")
        for j, (h, col) in enumerate(zip(HALF, COLORS)):
            yy = y + 0.27 - 0.18 * j
            c.segment((d - h, yy), (d + h, yy), color=col, width=style.VECTOR)
            c.point((d, yy), color=col, r=1.0)
    for j, (m, col) in enumerate(zip(METHODS, COLORS)):
        c.label((-6.8, 1.9 - 0.4 * j), rf"\text{{{m}}}", pos="right", size="scriptsize", color=col)
