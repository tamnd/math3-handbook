"""P1, Chapter 2, fig:cp-borel-cantelli. Twenty runs of two games of independent tosses, with a dot at each head.

In game (a) toss n shows a head with probability 1/n^2, in game (b) with probability 1/n. Each row is one run of the
first 200 tosses, drawn with a fixed seed. The sum of 1/n^2 is finite, and by the first lemma the heads stop; the
sum of 1/n is infinite, and by the second lemma they keep coming. The program checks that the runs of (a) have no
head after toss 40, and that 7 of the 20 runs of (b) have a head after toss 100; a run has one there with
probability 1/2, since P(no head at tosses 101 to 200) = 100/200.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RUNS, N = 20, 200
rng = np.random.default_rng(1909)
n = np.arange(1, N + 1)
U = rng.random((2, RUNS, N))
HEADS = [U[0] < 1 / n ** 2, U[1] < 1 / n]
assert not HEADS[0][:, 40:].any()
assert HEADS[1][:, 100:].any(axis=1).sum() == 7

ALT = ("Two panels, each with 20 rows and the tosses 1 to 200 across. In the left panel, with probability 1 over n "
       "squared, each row has a dot at toss 1 and at most a few more dots near the start. In the right panel, with "
       "probability 1 over n, the dots thin out to the right, but many rows still have dots far out.")


@figure("p1-borel-cantelli", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def borel_cantelli(a, b):
    for c, H, cap in ((a, HEADS[0], r"$\mathbb{P}(\text{head}) = 1/n^2$"),
                      (b, HEADS[1], r"$\mathbb{P}(\text{head}) = 1/n$")):
        for r in range(RUNS):
            y = RUNS - r
            c.segment((1, y), (N, y), color="light", width=style.GRID)
            for k in np.nonzero(H[r])[0]:
                c.point((k + 1, y), color="accent", r=1.3)
        for t in (1, 50, 100, 150, 200):
            c.tick((t, 0.3), length=2.5)
            c.label((t, 0.3), str(t), pos="below", size="scriptsize")
        c.text((100, -1.7), "toss $n$", pos="below", size="footnotesize")
        c.caption = cap
