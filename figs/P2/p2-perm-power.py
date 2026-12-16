"""P2, Chapter 8, fig:perm-power (08-perm-efficiency.md). Simulated power of the t, Wilcoxon and sign tests.

For n = 20 and the shifts theta = 0, 0.25, 0.5, 0.75, 1, the program draws 2000 samples of theta + Z (numpy generator,
seed 85, restarted for each panel), with Z standard normal in panel (a) and standard Cauchy in panel (b). Each test
is two-sided at the level 0.05: the t test rejects when |t| > t_{19, 0.025} = 2.0930; the signed-rank test rejects
when |W+ - 105| > 1.96 sqrt(717.5), its normal approximation without a continuity correction; the sign test rejects
when S <= 5 or S >= 15, the exact test of level 0.041. The program checks the powers quoted in the text: 0.56, 0.54,
0.39 for normal data at theta = 0.5, and 0.18, 0.51, 0.62 for Cauchy data at theta = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, R = 20, 2000
THETAS = [0, 0.25, 0.5, 0.75, 1.0]
TCRIT = 2.0930240544
WSD = math.sqrt(N * (N + 1) * (2 * N + 1) / 24)


def power(kind):
    rng = np.random.default_rng(85)
    out = []
    for th in THETAS:
        rt = rw = rs = 0
        for _ in range(R):
            z = (rng.standard_normal(N) if kind == "normal" else rng.standard_cauchy(N)) + th
            t = z.mean() / (z.std(ddof=1) / math.sqrt(N))
            rt += abs(t) > TCRIT
            ranks = np.empty(N)
            ranks[np.argsort(np.abs(z))] = np.arange(1, N + 1)
            w = ranks[z > 0].sum()
            rw += abs(w - N * (N + 1) / 4) > 1.959964 * WSD
            s = int((z > 0).sum())
            rs += s <= 5 or s >= 15
        out.append((rt / R, rw / R, rs / R))
    return out


NORMAL, CAUCHY = power("normal"), power("cauchy")
for got, want in ((NORMAL[2], (0.56, 0.54, 0.39)), (CAUCHY[4], (0.18, 0.51, 0.62))):
    assert all(abs(g - w) <= 0.005 for g, w in zip(got, want)), got

ALT = ("Two panels of power against the shift theta from 0 to 1, each with three curves through five points. Left, "
       "normal data: all three start near 0.05; the t test curve (solid) and the Wilcoxon curve (dashed) rise "
       "together to above 0.9 at theta = 1, and the sign test curve (dotted) rises more slowly. Right, Cauchy data: "
       "the sign test rises highest, to about 0.6, the Wilcoxon test reaches about 0.5, and the t test stays below "
       "0.2.")
STYLE = (("series1", "solid"), ("series2", "dashed"), ("series3", "dotted"))


@figure("p2-perm-power", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def pw(a, b):
    for c, res in ((a, NORMAL), (b, CAUCHY)):
        c.axes(0, 1, 0, 1, xlabel=r"\theta", ylabel=r"\text{power}", xticks=[0.25, 0.5, 0.75, 1],
               yticks=[0.25, 0.5, 0.75, 1], over=0.08)
        c.segment((0, 0.05), (1, 0.05), color="light", width=style.GRID)
        for j, (col, dash) in enumerate(STYLE):
            pts = [(th, r[j]) for th, r in zip(THETAS, res)]
            c.curve(pts, color=col, width=style.VECTOR, dash=dash)
            for p in pts:
                c.point(p, color=col, r=1.3)
    for j, name in enumerate((r"t", r"W^+", r"S")):
        b.label((1, CAUCHY[4][j]), name, pos="right", size="scriptsize")
