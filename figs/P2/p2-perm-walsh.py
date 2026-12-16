"""P2, Chapter 8, fig:perm-walsh (03-perm-signed-rank.md). Darwin's 15 differences and their 120 Walsh averages.

The differences, in eighths of an inch, are Darwin's crossed minus self-fertilized heights as tabled by Fisher (1935,
Section 21). The Walsh averages (x_i + x_j)/2, i <= j, are grouped in bins of width 4 and drawn as stacks of dots.
The program checks that there are 120 of them, that their median, the Hodges-Lehmann estimate, is 25, and that
W+ = 96.
"""

from collections import Counter
from statistics import median

from mhb.figlib import FULL, figure, style

D = [49, -67, 8, 16, 6, 23, 28, 41, 14, 29, 56, 24, 75, 60, -48]
N = len(D)
WALSH = [(D[i] + D[j]) / 2 for i in range(N) for j in range(i, N)]
HL = median(WALSH)
order = sorted(range(N), key=lambda i: abs(D[i]))
WPLUS = sum(r + 1 for r, i in enumerate(order) if D[i] > 0)
assert len(WALSH) == 120 and HL == 25 and WPLUS == 96
BINS = Counter(round(w / 4) for w in WALSH)
TOP = max(BINS.values())
YD = TOP + 3

ALT = ("Top: a row of 15 dots on a scale from -70 to 80, two of them negative at -67 and -48, the rest between 6 and "
       "75. Below: about 30 stacks of dots, the 120 Walsh averages, piled up between 0 and 50 and thin at both ends. "
       "A dashed vertical line at 25 marks their median.")


@figure("p2-perm-walsh", size=(FULL, 2.3), aspect="auto", alt=ALT)
def walsh(a):
    a.axes(-72, 80, -1, YD + 2, xlabel=r"\text{eighths of an inch}", ylabel="", xticks=[-60, -40, -20, 0, 20, 40, 60],
           yticks=(), origin=(-72, -1), zero="", over=2)
    for d in D:
        a.point((d, YD), color="ink", r=1.8)
    a.label((-72, YD + 1.1), r"\text{differences}", pos="right", size="scriptsize")
    for b, k in BINS.items():
        for j in range(k):
            a.point((4 * b, 0.9 * j), color="accent", r=1.5)
    a.label((-72, 2), r"\text{Walsh averages}", pos="right", size="scriptsize")
    a.segment((HL, -1), (HL, YD - 1), color="ink", width=style.CTRL, dash="dashed")
    a.label((HL, YD - 1), r"\hat\theta = 25", pos="right", size="scriptsize")
