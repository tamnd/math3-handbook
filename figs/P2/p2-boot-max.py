"""P2, Chapter 9, fig:boot-max (05-boot-consistency.md). The bootstrap fails for the maximum.

A sample of n = 50 values is drawn from the uniform law on (0, 1) (numpy generator, seed 50). The bootstrap law of
n(X_(n) - X*_(n)) is exact: P*(X*_(n) < x_(n) - t/n) = (k/n)^n, where k counts the data below x_(n) - t/n, so its
distribution function is the step curve 1 - (k(t)/n)^n. It jumps to 1 - (1 - 1/n)^n = 0.636 at t = 0. The smooth
curve is the true distribution function 1 - (1 - t/n)^n of n(1 - X_(n)), close to 1 - e^-t. The program checks the
jump and that the true law has no atom at 0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N = 50
X = np.sort(np.random.default_rng(50).uniform(0, 1, N))
TOP = X[-1]


def boot_cdf(t):
    k = np.count_nonzero(X < TOP - t / N)
    return 1 - (k / N) ** N


def true_cdf(t):
    return 1 - (1 - t / N) ** N if t >= 0 else 0.0


JUMP = boot_cdf(0)
assert abs(JUMP - (1 - (1 - 1 / N) ** N)) < 1e-12 and abs(JUMP - 0.636) < 0.0005
assert true_cdf(0) == 0

ALT = ("Two distribution functions on t from 0 to 5. The smooth curve rises from 0 like 1 minus e to the minus t. "
       "The step curve, the bootstrap law, jumps at once to 0.636 at t equal to 0, then climbs in steps above the "
       "smooth curve.")


@figure("p2-boot-max", size=(FULL, 1.9), aspect="auto", alt=ALT)
def maxplot(a):
    a.axes(0, 5, 0, 1.05, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 0.636, 1],
           yticklabels=["0.5", "0.636", "1"], zero="0")
    a.function(true_cdf, 0, 5, color="ink", width=style.CURVE)
    ts = sorted(set([0.0] + [float(N * (TOP - v)) + 1e-9 for v in X if N * (TOP - v) < 5]))
    pts = []
    for i, t in enumerate(ts):
        nxt = ts[i + 1] if i + 1 < len(ts) else 5.0
        pts += [(t, boot_cdf(t)), (nxt, boot_cdf(t))]
    a.curve(pts, color="accent", width=style.CURVE)
    a.point((0, JUMP), color="accent", r=1.6)
    a.label((2.2, true_cdf(2.2)), r"1 - (1 - t/n)^n", pos="below right", size="scriptsize")
    a.label((1.0, boot_cdf(1.0) + 0.04), r"P^*", pos="above", size="scriptsize", color="accent")
