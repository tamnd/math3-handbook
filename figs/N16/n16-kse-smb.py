"""N16, Chapter 8, fig:kse-smb. The information per symbol along ten random sequences of a Markov shift.

The sequences have the seeds 1 to 10 and 2000 symbols. The program asserts the entropy 0.5575 bits and that each
sequence ends within 0.06 bits of it.
"""

import math
import random

from mhb.figlib import FULL, figure

P = ((0.9, 0.1), (0.5, 0.5))
LAW = (5 / 6, 1 / 6)
RATE = -sum(LAW[i] * t * math.log2(t) for i in (0, 1) for t in P[i])
N, FIRST = 2000, 25


def path(seed):
    """The pairs of n and -(1/n) log2 of the probability of the first n symbols."""
    rng = random.Random(seed)
    x = 0 if rng.random() < LAW[0] else 1
    info, out = -math.log2(LAW[x]), []
    for n in range(1, N + 1):
        out.append((n, info / n))
        y = 0 if rng.random() < P[x][0] else 1
        info -= math.log2(P[x][y])
        x = y
    return out


PATHS = [path(s) for s in range(1, 11)]
assert abs(RATE - 0.5575) < 5e-5 and all(abs(p[-1][1] - RATE) < 0.06 for p in PATHS)

ALT = ("Nine thin grey curves and one thicker colored curve against n from 25 to 2000. At the left they spread "
       "between about 0.15 and 0.95, and at the right they are close to a level line at 0.5575.")


@figure("n16-kse-smb", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def smb(c):
    c.axes(0, 2080, 0, 1, xlabel="n", ylabel="", xticks=[500, 1000, 1500, 2000], yticks=[0.25, 0.5, 0.75, 1],
           yticklabels=["0.25", "0.50", "0.75", "1.00"], over=0.0)
    for k, p in enumerate(PATHS):
        pts = [q for q in p if q[0] >= FIRST and q[0] % 8 == 0]
        assert all(0 < y < 1 for _, y in pts)
        c.polyline(pts, color="accent" if k == 0 else "muted", width=1.0 if k == 0 else 0.4)
    c.segment((0, RATE), (N, RATE), color="ink", width=0.8, dash="dashed")
    c.label((N, RATE), "0.5575", pos="right", size="scriptsize", gap=3)
