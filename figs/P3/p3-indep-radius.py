"""P3, Chapter 3, fig:indep-radius. The radius of convergence of a random power series is the same for each sample.

For twenty samples (Python's random with the seeds 1 to 20) of independent standard normal coefficients X_1, X_2,
..., the estimate R_N = 1 / max_{N/2 < j <= N} |X_j|^{1/j} of the radius of convergence of sum X_n z^n, against
log10 N for N = 10, 20, 50, ..., 10^4. The twenty curves meet at 1, the radius for each sample by the 0-1 law and
the computation of the text. The program checks that all twenty estimates at N = 10^4 lie in [0.99, 1.001].
"""

import math
import random

from mhb.figlib import FULL, figure

NS = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
PATHS = []
for seed in range(1, 21):
    rng = random.Random(seed)
    logs = [math.log(abs(rng.gauss(0, 1))) / j for j in range(1, NS[-1] + 1)]
    PATHS.append([(math.log10(n), math.exp(-max(logs[n // 2:n]))) for n in NS])
assert all(0.99 <= p[-1][1] <= 1.001 for p in PATHS)
LO = min(y for p in PATHS for _, y in p)

ALT = ("Against log10 N from 1 to 4, twenty thin curves that start spread between about " + f"{LO:.1f}"
       + " and 1 at N = 10 and close in on the dashed level 1 as N grows.")


@figure("p3-indep-radius", size=(FULL, 2.0), aspect="auto", alt=ALT)
def radius(c):
    y0 = math.floor(LO * 10) / 10
    c.axes(1, 4.2, y0, 1.08, xlabel=r"\log_{10} N", ylabel="", xticks=[1, 2, 3, 4], yticks=[y0, 1],
           origin=(1, y0), over=0.04)
    c.helper((1, 1), (4, 1))
    for p in PATHS:
        c.curve(p, color="accent", width=0.5)
    c.caption = r"$R_N = 1 / \max_{N/2 < j \le N} \lvert X_j\rvert^{1/j}$ for $20$ samples"
