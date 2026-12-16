"""P2, Chapter 8, fig:perm-opening (index.md). Sara's 8 bean heights and the 70 splits into two groups of 4.

The treated heights are 31, 32, 30, 28 and the control heights 24, 22, 25, 29 (cm); they were drawn once as rounded
normal values (numpy generator, seed 7, means 31 and 25, standard deviation 3). The right panel lists all 70 ways to
choose 4 of the 8 heights as the treated group and draws the histogram of the differences of the two means; the
difference is (2s - 221)/4 for a treated sum s, so the values are 0.5 apart. The program checks the observed
difference 5.25 and that 2 of the 70 splits reach it (p = 2/70 = 0.029), and 4 of 70 in absolute value.
"""

from collections import Counter
from itertools import combinations

from mhb.figlib import FULL, figure, style

T = [31, 32, 30, 28]
C = [24, 22, 25, 29]
Z = T + C
OBS = sum(T) / 4 - sum(C) / 4
DIFFS = []
for S in combinations(range(8), 4):
    s = sum(Z[i] for i in S)
    DIFFS.append(s / 4 - (sum(Z) - s) / 4)
assert OBS == 5.25 and len(DIFFS) == 70
assert sum(d >= OBS for d in DIFFS) == 2
assert sum(abs(d) >= OBS for d in DIFFS) == 4
COUNT = Counter(DIFFS)

ALT = ("Left: two rows of dots on a height scale from 20 to 34 cm. The treated row has filled dots at 28, 30, 31 and "
       "32; the control row has hollow dots at 22, 24, 25 and 29. Right: a histogram of the 70 differences of means, "
       "symmetric about 0 and spread from -5.75 to 5.75, with bars of height 1 to 5. The two bars at 5.25 and 5.75 "
       "are dark, and an arrow marks the observed difference 5.25; the others are light.")


@figure("p2-perm-opening", size=(FULL, 2.0), panels=2, share=False, ratios=(1, 1.35), aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(20, 34, -0.7, 1.9, xlabel=r"\text{cm}", ylabel="", xticks=[20, 22, 24, 26, 28, 30, 32, 34], yticks=(),
           origin=(20, -0.7), zero="", over=0.6)
    for v in T:
        a.point((v, 1.0), color="accent", r=2.2)
    for v in C:
        a.point((v, 0.0), color="ink", hollow=True, r=2.2)
    a.label((20.3, 1.38), r"\text{treated}", pos="right", size="scriptsize")
    a.label((20.3, 0.38), r"\text{control}", pos="right", size="scriptsize")
    hmax = max(COUNT.values())
    b.axes(-6, 6, 0, hmax + 0.6, xlabel=r"\bar x - \bar y", ylabel="", xticks=[-6, -4, -2, 0, 2, 4, 6],
           yticks=[2, 4, 6], origin=(-6, 0), zero="", over=0.4)
    for d, k in sorted(COUNT.items()):
        dark = d >= OBS - 1e-9
        b.region([(d - 0.2, 0), (d + 0.2, 0), (d + 0.2, k), (d - 0.2, k)], color="accent", k=0.25 if dark else 0.8,
                 edge="accent", width=style.CTRL)
    b.segment((OBS, 1.15), (OBS, 2.4), color="ink", width=style.CTRL, arrow="<-")
    b.label((OBS, 2.4), r"\text{observed } 5.25", pos="above", size="scriptsize")
