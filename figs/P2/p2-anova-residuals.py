"""P2, Chapter 11, fig:anova-residuals (07-anova-assumptions.md). Residuals against fitted values.

Four simulated groups of 15 (seed 5) with the means 2, 4, 6 and 8. Left: the standard deviation is 1 in every group.
Right: it is a quarter of the mean, 0.5 to 2. The program checks that the spread of the residuals grows on the right
and not on the left.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

MU = np.array([2.0, 4, 6, 8])
rng = np.random.default_rng(5)
Z = rng.standard_normal((4, 15))
DATA = {"left": MU[:, None] + Z, "right": MU[:, None] + (MU / 4)[:, None] * Z}
FIT = {k: v.mean(axis=1) for k, v in DATA.items()}
RES = {k: v - FIT[k][:, None] for k, v in DATA.items()}
SDL, SDR = RES["left"].std(axis=1, ddof=1), RES["right"].std(axis=1, ddof=1)
assert SDL.max() / SDL.min() < 2 and SDR[3] / SDR[0] > 3
ALT = ("Two panels of residuals against fitted values near 2, 4, 6 and 8, with a line at 0. Left: four vertical "
       "bands of nearly the same height, about 3 to 4. Right: the bands widen from about 1.5 to about 9, like a "
       "funnel.")


@figure("p2-anova-residuals", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def residuals(a, b):
    for p, k, cap in ((a, "left", "equal variances"), (b, "right", "variance grows with the mean")):
        p.axes(1, 9, -5, 5, xlabel=r"\text{fitted}", ylabel="e", xticks=[2, 4, 6, 8], yticks=[-4, -2, 2, 4],
               origin=(1, -5), zero="", over=0.2)
        p.segment((1, 0), (9, 0), color="muted", width=style.CTRL, dash="dashed")
        for i in range(4):
            for r in RES[k][i]:
                p.point((FIT[k][i], r), color="accent", r=1.1)
        p.caption = cap
