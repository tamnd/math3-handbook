"""N12, Chapter 3, fig:spbd-pvm. Distribution functions of the form <x, E((-inf, lambda]) x>.

(a) A = diag(0.2, 0.5, 0.5, 0.9) and x = (1, 1, 1, 1)/2: E((-inf, lambda]) is the diagonal projection onto the
coordinates with eigenvalue <= lambda, so the function is a staircase with jumps 1/4, 1/2, 1/4 at 0.2, 0.5, 0.9. The
program computes it from the projections and checks the jumps. (b) M_x on L^2[0, 1] and u = 1: E((-inf, lambda]) is the
multiplication by the indicator of [0, lambda], so the function is the ramp min(max(lambda, 0), 1), checked by a midpoint
sum. The staircase is drawn right continuous: a full dot at the value after each jump, a hollow dot before it.
"""

import numpy as np

from mhb.figlib import FULL, figure

D = np.array([0.2, 0.5, 0.5, 0.9])
X = np.full(4, 0.5)


def stair(lam):
    p = np.diag((D <= lam).astype(float))
    return float(X @ p @ X)


JUMPS = [(0.2, 0.25), (0.5, 0.5), (0.9, 0.25)]
for t, j in JUMPS:
    assert abs(stair(t) - stair(t - 1e-9) - j) < 1e-15
assert stair(-1) == 0 and abs(stair(1) - 1) < 1e-15
U = (np.arange(10000) + 0.5) / 10000
for lam in (0.1, 0.37, 0.8):
    assert abs(np.mean(U <= lam) - lam) < 1e-4

X0, X1 = -0.2, 1.2
ALT = ("Two panels. Left: a staircase that is 0 up to 0.2, jumps to 1/4, jumps at 0.5 to 3/4, and at 0.9 to 1. "
       "Right: a ramp that is 0 for negative lambda, rises in a straight line from 0 to 1 on [0, 1], and stays at 1.")


@figure("n12-spbd-pvm", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def pvm(a, b):
    for c in (a, b):
        c.axes(X0, X1, 0, 1.1, xlabel=r"\lambda", ylabel="", xticks=[0.5, 1], yticks=[0.25, 0.5, 0.75, 1],
               yticklabels=["", "", "", "1"])
    steps = [X0] + [t for t, _ in JUMPS] + [X1]
    for i in range(len(steps) - 1):
        y = stair(steps[i])
        a.path([(steps[i], y), (steps[i + 1], y)], color="accent", width=1.2)
    for t, j in JUMPS:
        a.point((t, stair(t) - j), color="accent", hollow=True, r=1.7)
        a.point((t, stair(t)), color="accent", r=1.7)
        a.path([(t, 0), (t, 0.03)], color="ink", width=0.5)
    a.label((0.2, 0), "0.2", pos="below", size="scriptsize")
    a.label((0.9, 0), "0.9", pos="below", size="scriptsize")
    b.path([(X0, 0), (0, 0), (1, 1), (X1, 1)], color="accent", width=1.2)
    a.caption = r"$\operatorname{diag}(0.2, 0.5, 0.5, 0.9)$"
    b.caption = r"$M_x$ and the function $1$"
