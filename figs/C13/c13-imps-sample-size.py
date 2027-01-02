"""C13, Chapter 4, fig:imps-sample-size. The mean of |I_n(1) - 1| over 100 runs against log n, for the target
N(a, 1), the proposal N(0, 1) and a = 2, 3, 4, so that w(x) = e^(a x - a^2/2) and L = a^2/2. Run k draws one stream
of 10^6 standard normals with numpy's default_rng([2026, 400 + k]), k = 0, ..., 99, and the three shifts use the
same stream. The value at n = 1 is compared with the exact mean E|w(X) - 1| = 2(2 Phi(a/2) - 1)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

SHIFTS = [(2, "series1"), (3, "series2"), (4, "series3")]
RUNS = 100
NMAX = 10 ** 6
NS = np.unique(np.round(10 ** (np.arange(0, 25) / 4)).astype(np.int64))


def curves():
    err = {a: np.zeros(len(NS)) for a, _ in SHIFTS}
    for k in range(RUNS):
        z = np.random.default_rng([2026, 400 + k]).standard_normal(NMAX)
        for a, _ in SHIFTS:
            s = np.cumsum(np.exp(a * z - a * a / 2))[NS - 1]
            err[a] += np.abs(s / NS - 1)
    return {a: e / RUNS for a, e in err.items()}


ERR = curves()
for a, _ in SHIFTS:
    exact = 2 * (2 * 0.5 * (1 + math.erf(a / 2 / math.sqrt(2))) - 1)
    # the mean over 100 runs misses the heavy right tail of w, so it falls short of the exact value for a > 2
    assert 0.9 < ERR[a][0] < exact + 0.25 and (a > 2 or abs(ERR[a][0] - exact) < 0.25), (a, ERR[a][0], exact)
    assert ERR[a][-1] < 0.6
assert ERR[2][-1] < 0.01 and ERR[4][-1] > ERR[3][-1] > ERR[2][-1]

ALT = ("A plot of the mean error of the estimate of 1 against log n from 0 to 14, for the shifts a = 2, 3 and 4. "
       "Each curve starts between 1.3 and 1.7, falls slowly while log n is below a^2/2, and falls steadily after "
       "it; a short vertical line marks a^2/2 at 2, 4.5 and 8.")


@figure("c13-imps-sample-size", size=(FULL, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 14, 0, 2, xlabel=r"\log n", ylabel=r"\text{mean error}", xticks=range(0, 15, 2),
           yticks=[0, 0.5, 1, 1.5, 2], over=0.3)
    for a, col in SHIFTS:
        pts = [(math.log(n), e) for n, e in zip(NS, ERR[a])]
        c.curve(pts, color=col)
        c.segment((a * a / 2, 1.65), (a * a / 2, 1.85), color=col, width=style.VECTOR)
        c.label((a * a / 2, 1.85), f"a = {a}", pos="above", color=col, size="footnotesize")
