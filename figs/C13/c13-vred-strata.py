"""C13, Chapter 3, fig:vred-strata. (a) A stratified sample of the unit square: the grid of 8 x 8 squares of side 1/8
and one uniform point in each, from numpy's generator with the seed 3600. (b) 64 independent uniform points with the
seed 3601, on the same grid. Checked: in (a) every square holds one point; in (b) at least ten squares are empty."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import numpy as np  # noqa: E402

K = 8
CELLS = np.array([(i, j) for i in range(K) for j in range(K)], dtype=float)
STRAT = (CELLS + np.random.default_rng(3600).random((K * K, 2))) / K
CRUDE = np.random.default_rng(3601).random((K * K, 2))


def counts(p):
    idx = np.floor(p * K).astype(int)
    out = np.zeros((K, K), dtype=int)
    for a, b in idx:
        out[a, b] += 1
    return out


assert (counts(STRAT) == 1).all()
EMPTY = int((counts(CRUDE) == 0).sum())
assert EMPTY >= 10, EMPTY
GAP = 1.35

ALT = (f"Two unit squares side by side, each cut into an 8 by 8 grid. In the left square every small square holds "
       f"exactly one dot, so the dots cover the square evenly. In the right square 64 independent dots form clumps, "
       f"and {EMPTY} small squares are empty.")


@figure("c13-vred-strata", size=(FULL, 2.7), aspect="equal", alt=ALT)
def draw(c):
    for dx, pts, tag in ((0.0, STRAT, "(a)"), (GAP, CRUDE, "(b)")):
        for t in range(K + 1):
            c.segment((dx + t / K, 0), (dx + t / K, 1), color="muted", width=style.GRID)
            c.segment((dx, t / K), (dx + 1, t / K), color="muted", width=style.GRID)
        c.polygon([(dx, 0), (dx + 1, 0), (dx + 1, 1), (dx, 1)], color="ink", width=style.CTRL)
        c.scatter(np.c_[pts[:, 0] + dx, pts[:, 1]], color="accent", r=1.3)
        c.text((dx + 0.5, -0.04), tag, pos="below", size="footnotesize")
