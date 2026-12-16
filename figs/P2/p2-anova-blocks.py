"""P2, Chapter 11, fig:anova-blocks (06-anova-blocks.md). Student's sleep data as two groups and as ten blocks.

The data are SLEEP1 and SLEEP2 (anovakit), the extra hours of sleep of ten patients under two drugs. The program
checks the block table: treatments 12.482, patients 58.078, error 6.808, F = 16.50 = 4.062^2, and that nine of the
ten differences are positive and one is 0.
"""

import numpy as np
from anovakit import SLEEP1, SLEEP2

from mhb.figlib import FULL, figure, style

Y = np.array([SLEEP1, SLEEP2])
GM = Y.mean()
SSTR = 10 * ((Y.mean(axis=1) - GM) ** 2).sum()
SSBL = 2 * ((Y.mean(axis=0) - GM) ** 2).sum()
SSE = ((Y - GM) ** 2).sum() - SSTR - SSBL
D = Y[1] - Y[0]
assert np.allclose([SSTR, SSBL, SSE], [12.482, 58.078, 6.808], atol=1e-3)
assert abs(SSTR / (SSE / 9) - 16.50) < 0.01 and abs(D.mean() / (D.std(ddof=1) / np.sqrt(10)) - 4.062) < 1e-3
assert (D > 0).sum() == 9 and (np.abs(D) < 1e-9).sum() == 1
ALT = ("Two panels of hours of extra sleep, from -1.6 to 5.5. Left: two columns of ten dots for drug 1 and drug 2, "
       "which overlap. Right: ten lines, one for each patient, from the value under drug 1 to the value under drug 2; "
       "nine lines rise and one is flat.")


@figure("p2-anova-blocks", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def blocks(a, b):
    for p in (a, b):
        p.axes(0.4, 2.6, -2, 6, xlabel="", ylabel=r"\text{hours}", xticks=[], yticks=[-1, 1, 3, 5], origin=(0.4, -2),
               zero="", over=0.2)
        p.label((1, -2), r"\text{drug 1}", pos="below", size="scriptsize")
        p.label((2, -2), r"\text{drug 2}", pos="below", size="scriptsize")
    for i in range(2):
        vals = list(Y[i])
        for k, v in enumerate(vals):
            dx = 0.08 * vals[:k].count(v)
            a.point((i + 1 + dx, v), color="ink", r=1.4)
        a.segment((i + 0.75, Y[i].mean()), (i + 1.25, Y[i].mean()), color="accent", width=style.CURVE)
    a.caption = "two groups"
    for j in range(10):
        b.segment((1, Y[0, j]), (2, Y[1, j]), color="accent", width=style.CTRL)
        b.point((1, Y[0, j]), color="ink", r=1.2)
        b.point((2, Y[1, j]), color="ink", r=1.2)
    b.caption = "ten patients"
