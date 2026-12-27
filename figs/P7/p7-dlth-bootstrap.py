"""P7, Chapter 6, fig:dlth-bootstrap. The distribution function of the studentized mean of 20 exponential values from 200000
simulated samples, the one of N(0, 1), and the bootstrap one from 100000 draws from a single sample.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

N = 20
RNG = np.random.default_rng(3)


def studentized(rows, center):
    return np.sort(math.sqrt(N) * (rows.mean(axis=1) - center) / rows.std(axis=1, ddof=1))


TRUE = np.concatenate([studentized(RNG.exponential(size=(50000, N)), 1.0) for _ in range(4)])
TRUE.sort()
DATA = RNG.exponential(size=N)
BOOT = np.concatenate([studentized(DATA[RNG.integers(0, N, size=(50000, N))], DATA.mean()) for _ in range(2)])
BOOT.sort()


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def share(values, x):
    return float(np.searchsorted(values, x, side="right")) / len(values)


XS = [-4 + 0.1 * i for i in range(71)]
FAR_NORMAL = max(abs(share(TRUE, x) - cdf(x)) for x in XS)
FAR_BOOT = max(abs(share(TRUE, x) - share(BOOT, x)) for x in XS)
assert abs(FAR_NORMAL - 0.070) < 0.002 and abs(FAR_BOOT - 0.020) < 0.003
assert abs(share(TRUE, -2) - 0.082) < 0.002 and abs(share(BOOT, -2) - 0.097) < 0.003

ALT = ("Three rising curves from 0 to 1. On the left the solid and the dotted curve are close together and above the dashed one: at -2 they "
       "have the heights 0.08 and 0.10, and the dashed one has the height 0.02. On the right the three curves nearly meet.")


@figure("p7-dlth-bootstrap", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def bootstrap(c):
    c.axes(-4, 3, 0, 1.05, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2], yticks=[0.5, 1], over=0.1, zero="", origin=(-4, 0))
    c.construction((-4, 1), (3, 1))
    c.curve([(x, cdf(x)) for x in XS], color="ink", width=0.9, dash="dashed")
    c.curve([(x, share(BOOT, x)) for x in XS], color="ink", width=1.3, dash="dotted")
    c.curve([(x, share(TRUE, x)) for x in XS])
