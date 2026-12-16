"""P2, Chapter 11, fig:anova-power (03-anova-expected.md). The power of the F test against the effect size.

For k = 4 groups of n = 5, 10 and 20, and the effect sizes f = 0, 0.1, ..., 1, the program simulates 4000 data sets
(seed 2) with sigma = 1 and the effects proportional to (-3, -1, 1, 3), scaled so that sqrt(mean of alpha^2) = f. It
checks that the power at f = 0 is near 0.05 and that at f = 0.4 it is near 0.22, 0.50 and 0.84.
"""

import numpy as np
from anovakit import fupper

from mhb.figlib import FULL, figure, style

K, RUNS = 4, 4000
NS = (5, 10, 20)
FS = np.round(np.arange(0, 1.01, 0.1), 2)
BASE = np.array([-3.0, -1, 1, 3]) / np.sqrt(5)
rng = np.random.default_rng(2)


def power(n, f):
    y = rng.standard_normal((RUNS, K, n)) + (f * BASE)[None, :, None]
    m = y.mean(axis=2)
    ssb = n * ((m - m.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)
    ssw = ((y - m[:, :, None]) ** 2).sum(axis=(1, 2))
    return ((ssb / (K - 1)) / (ssw / (K * n - K)) > fupper(0.05, K - 1, K * n - K)).mean()


POW = {n: [power(n, f) for f in FS] for n in NS}
for n, want in zip(NS, (0.22, 0.50, 0.84)):
    assert abs(POW[n][0] - 0.05) < 0.012 and abs(POW[n][4] - want) < 0.025, (n, POW[n][0], POW[n][4])
print({n: np.round(POW[n], 3).tolist() for n in NS})

ALT = ("Three rising curves of power against the effect size f from 0 to 1, for groups of 5, 10 and 20. All start "
       "at 0.05. The curve for 20 reaches 0.84 at f = 0.4 and 1 by f = 0.7; the curve for 10 is 0.50 at f = 0.4; the "
       "curve for 5 is 0.22 at f = 0.4 and 0.92 at f = 1.")


@figure("p2-anova-power", size=(FULL, 2.1), aspect="auto", alt=ALT)
def powerplot(c):
    c.axes(0, 1.05, 0, 1.05, xlabel="f", ylabel=r"\text{power}", xticks=[0.2, 0.4, 0.6, 0.8, 1],
           yticks=[0.25, 0.5, 0.75, 1], zero="0")
    c.segment((0, 0.05), (1, 0.05), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0.4, 0), (0.4, 1), color="muted", width=style.CTRL, dash="dotted")
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        c.curve(list(zip(FS, POW[n])), color=col)
        for x, p in zip(FS, POW[n]):
            c.point((x, p), color=col, r=1.2)
    c.label((0.62, POW[5][6]), "n = 5", pos="below right", size="scriptsize", color="series1")
    c.label((0.52, POW[10][5]), "n = 10", pos="above left", size="scriptsize", color="series2")
    c.label((0.3, POW[20][3]), "n = 20", pos="above left", size="scriptsize", color="series3")
