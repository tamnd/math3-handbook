"""P2, Chapter 6, fig:hyt-table (07-hyt-chi-squared.md). Mosaic plots of a 2 by 3 table.

Minh's table: 200 students, 100 living on campus and 100 at home, by the place where they study (library, home,
cafe). The counts are simulated with random.Random(6) from row probabilities (0.45, 0.35, 0.20) and
(0.30, 0.40, 0.30). Each column has the width of its total (72, 71, 57); the lower part of a column is the share of
students on campus. Left: the shares under independence, all 0.5. Right: the observed shares 44/72, 35/71, 21/57.
The program redoes the simulation and asserts the counts and Pearson's statistic 7.517.
"""

import random

from mhb.figlib import FULL, figure, style

R = random.Random(6)
PROBS = [[0.45, 0.35, 0.20], [0.30, 0.40, 0.30]]
TABLE = [[0, 0, 0], [0, 0, 0]]
for i in range(2):
    for _ in range(100):
        u = R.random()
        j = 0 if u < PROBS[i][0] else (1 if u < PROBS[i][0] + PROBS[i][1] else 2)
        TABLE[i][j] += 1
assert TABLE == [[44, 35, 21], [28, 36, 36]]
COL = [TABLE[0][j] + TABLE[1][j] for j in range(3)]
E = [[100 * c / 200 for c in COL] for _ in range(2)]
X2 = sum((TABLE[i][j] - E[i][j]) ** 2 / E[i][j] for i in range(2) for j in range(3))
assert round(X2, 3) == 7.517

ALT = ("Two mosaic plots, each a unit square cut into three columns of widths 72, 71 and 57 for library, home and "
       "cafe. In the left plot each column is split at height 0.5. In the right plot the lower, shaded part has the "
       "heights 0.61, 0.49 and 0.37.")
NAMES = ["library", "home", "cafe"]
GAP = 0.02


def mosaic(a, shares):
    a.axes(0, 1 + 2 * GAP, 0, 1, xlabel="", ylabel="", xticks=(), yticks=[0.5, 1], zero="0", over=0.05)
    x = 0.0
    for j, c in enumerate(COL):
        w = c / 200
        s = shares[j]
        a.path([(x, 0), (x + w, 0), (x + w, s), (x, s)], color="accent", width=style.CONSTR, closed=True)
        a.region([(x, 0), (x + w, 0), (x + w, s), (x, s)], color="accent", k=style.REGION_STRONG)
        a.path([(x, s), (x + w, s), (x + w, 1), (x, 1)], color="muted", width=style.CONSTR, closed=True)
        a.label((x + w / 2, 0), NAMES[j], pos="below", size="footnotesize", math=False)
        x += w + GAP


@figure("p2-hyt-table", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def table(a, b):
    mosaic(a, [0.5, 0.5, 0.5])
    a.caption = "under independence"
    mosaic(b, [TABLE[0][j] / COL[j] for j in range(3)])
    b.caption = "observed"
