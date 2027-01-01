"""C13, Chapter 8, fig:drmc-batch-means. Batch means estimates of sigma^2 = 19 for the AR(1) chain with rho = 0.9,
f(x) = x and n = 10^6, against the batch size b on a log scale. The dots and bars are the table of Section 8.9, from
the Go program in examples/C13/drift with the seeds (2026, 890) to (2026, 909): the mean of 20 runs, with bars of two
standard deviations of one run. Dashed: the bias expansion 19 - 180/b. Dotted: 19. Checked: a rerun here of 20 chains
with numpy's generator and the seed 89 gives, for each b, a mean within 4 standard errors (the larger of the two) of
the table; 19 - 180/b is within 2 standard errors of the table for b >= 100."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

BS = [10, 30, 100, 300, 1000, 3000, 10000]
MEAN = [7.28, 13.27, 17.21, 18.49, 18.89, 19.07, 19.17]
SE = [0.01, 0.03, 0.05, 0.10, 0.20, 0.24, 0.63]
SD = [0.05, 0.13, 0.24, 0.45, 0.89, 1.06, 2.80]
RHO, N, RUNS = 0.9, 10 ** 6, 20
S = math.sqrt(1 - RHO * RHO)


def batch_var(x, b):
    a = len(x) // b
    y = x[: a * b].reshape(a, b).mean(axis=1)
    return b / (a - 1) * ((y - y.mean()) ** 2).sum()


RNG = np.random.default_rng(89)
Z = np.empty((N, RUNS))
Z[0] = RNG.standard_normal(RUNS)
E = S * RNG.standard_normal((N, RUNS))
for k in range(1, N):
    Z[k] = RHO * Z[k - 1] + E[k]
EST = np.array([[batch_var(Z[:, r], b) for r in range(RUNS)] for b in BS])
for i, b in enumerate(BS):
    m, se = EST[i].mean(), EST[i].std(ddof=1) / math.sqrt(RUNS)
    assert abs(m - MEAN[i]) < 4 * max(se, SE[i]), (b, m, se)
    if b >= 100:
        assert abs(19 - 180 / b - MEAN[i]) < 2 * SE[i], b

ALT = ("Seven dots against the batch size from 10 to 10000 on a log scale. The dot at 10 is at 7.3, far below the "
       "dotted line at 19. The dots rise to 13.3 at 30, 17.2 at 100 and 18.5 at 300, and then stay near 19. The "
       "dashed curve 19 minus 180 over b passes a little below the dot at 30 and through the dots from 100 on. The "
       "error bars are short at small b and grow with b, to about plus or minus 5.6 at 10000.")


@figure("c13-drmc-batch-means", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def draw(cv):
    sy = 0.2
    cv.axes(1, 4, 0, 25 * sy, xlabel=r"\log_{10} b", ylabel=r"\hat\sigma^2_{BM}", xticks=[1, 2, 3, 4],
            yticks=[5 * sy * k for k in range(6)], yticklabels=[str(5 * k) for k in range(6)], origin=(1, 0),
            over=0.2, zero="")
    cv.segment((1, 19 * sy), (4, 19 * sy), color="muted", width=style.CTRL, dash="dotted")
    t = np.linspace(math.log10(10), 4, 200)
    cv.curve(np.c_[t, (19 - 180 / 10 ** t) * sy], color="series2", width=style.VECTOR, dash="dashed")
    for b, m, d in zip(BS, MEAN, SD):
        x = math.log10(b)
        cv.segment((x, (m - 2 * d) * sy), (x, (m + 2 * d) * sy), color="series1", width=style.VECTOR)
        cv.point((x, m * sy), r=1.6, color="series1")
