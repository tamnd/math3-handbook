"""C5, Chapter 7, fig:kmc-plusplus. Data with a known optimum: nine groups of 10, 15, ..., 50 points in discs of
radius 1 around the points (20i, 20j) (seed 20261221, see known_optimum in _kmc.py). Two groups are at least
Delta = 18.1334 apart, and Delta^2 > 2 W* with W* = 130.3606 the cost of the groups, so the groups are the optimal
partition for k = 9 (Section 7.4). With one generator (seed 5), 100 runs of Lloyd's algorithm from random seeds,
then 100 runs from k-means++ seeds. The figure shows the ratio of the final cost to W* on a log scale, as two box
plots (quartiles, median, and whiskers to the least and the largest ratio) with the 100 ratios as dots beside each
box. The program checks the numbers of the text and of the computing exercise: the mean, worst and median ratios,
the runs at the optimum, the ratios of the seeds before Lloyd's algorithm, and the mean number of steps."""

import math

import numpy as np

from _kmc import Rng, known_optimum, lloyd, seed_plusplus, seed_random, sqdist, wcss
from mhb.figlib import WIDE, figure

X, G = known_optimum()
WSTAR = wcss(X, G)
DELTA = min(math.sqrt(sqdist(X[G == a], X[G == b]).min()) for a in range(9) for b in range(a + 1, 9))
assert len(X) == 270 and round(WSTAR, 4) == 130.3606 and round(DELTA, 4) == 18.1334 and DELTA * DELTA > 2 * WSTAR
r = Rng(5)
RATIO, SEED, STEPS = [], [], []
for pp in (False, True):
    rat, sd, st = [], [], []
    for _ in range(100):
        M0 = seed_plusplus(r, X, 9) if pp else seed_random(r, X, 9)
        sd.append(sqdist(X, M0).min(1).sum() / WSTAR)
        _, _, trace, steps = lloyd(X, M0)
        rat.append(trace[-1] / WSTAR)
        st.append(steps)
    RATIO.append(np.array(rat))
    SEED.append(np.array(sd))
    STEPS.append(np.mean(st))
RND, PP = RATIO
assert [round(RND.mean(), 2), round(RND.max(), 2), round(np.median(RND), 2)] == [63.56, 176.34, 57.67]
assert [round(PP.mean(), 3), round(PP.max(), 2), round(np.median(PP), 2)] == [2.160, 22.57, 1.0]
assert (RND < 1 + 1e-9).sum() == 4 and (PP < 1 + 1e-9).sum() == 94 and RATIO[0].min() > 1 - 1e-9
assert [round(SEED[0].mean(), 2), round(SEED[0].max(), 2)] == [243.65, 455.27]
assert [round(SEED[1].mean(), 3), round(SEED[1].max(), 2)] == [4.286, 43.66]
assert [round(s, 2) for s in STEPS] == [4.62, 1.13]
assert round(8 * (math.log(9) + 2), 2) == 33.58 and SEED[1].mean() < 8 * (math.log(9) + 2)

ALT = ("Two box plots on a log scale from 1 to 300, the ratio of the cost to the optimum. Random seeding: a tall box "
       "from about 31 to 92 with the median near 58, whiskers from 1 to 176, and dots spread over the whole range. "
       "k-means++: the box shrinks to a line at 1, where 94 of the 100 dots lie; six dots lie near 19 to 23.")


def y(v):
    return math.log10(v)


@figure("c5-kmc-plusplus", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plusplus(c):
    c.axes(0, 4, 0, y(300), xlabel="", ylabel=r"W / W^{*}", xticks=(), yticks=[y(v) for v in (1, 3, 10, 30, 100)],
           yticklabels=["1", "3", "10", "30", "100"], zero="", over=0.1)
    for x0, v, name in ((1.0, RND, "random seeds"), (2.8, PP, "k-means++")):
        q1, med, q3 = np.percentile(v, [25, 50, 75])
        lo, hi = v.min(), v.max()
        c.polygon([(x0 - 0.35, y(q1)), (x0 + 0.35, y(q1)), (x0 + 0.35, y(q3)), (x0 - 0.35, y(q3))], color="ink",
                  width=0.6)
        c.segment((x0 - 0.35, y(med)), (x0 + 0.35, y(med)), color="ink", width=1.2)
        for a, b in ((lo, q1), (q3, hi)):
            c.segment((x0, y(a)), (x0, y(b)), color="ink", width=0.5)
        for e in (lo, hi):
            c.segment((x0 - 0.15, y(e)), (x0 + 0.15, y(e)), color="ink", width=0.5)
        rng = Rng(1)
        for w in v:
            c.point((x0 + 0.55 + 0.3 * rng.float(), y(w)), color="muted", r=0.8)
        c.text((x0 + 0.2, -0.22), name, size="footnotesize")
