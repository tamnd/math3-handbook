"""P8, Chapter 7, fig:mci-diagonal. A diagonal and a full Gaussian matrix with the variance sigma^2 = 1.

For n = 2, 4, ..., 256 the program draws 200 diagonal matrices with N(0, 1) entries and 200 symmetric matrices with
independent N(0, 1) entries on and above the diagonal, with a fixed seed, and computes the mean norm divided by sigma,
which is 1 and sqrt(n). It checks that the means are below sqrt(2 log(2n)).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SIZES = [2**k for k in range(1, 9)]
DRAWS = 200
rng = np.random.default_rng(8)
DIAG, FULLM = [], []
for n in SIZES:
    DIAG.append(np.abs(rng.standard_normal((DRAWS, n))).max(axis=1).mean())
    total = 0.0
    for _ in range(DRAWS):
        g = np.triu(rng.standard_normal((n, n)))
        s = g + np.triu(g, 1).T
        total += np.abs(np.linalg.eigvalsh(s)).max()
    FULLM.append(total / DRAWS / math.sqrt(n))
BOUND = [math.sqrt(2 * math.log(2 * n)) for n in SIZES]
print("diagonal", np.round(DIAG, 3), "full", np.round(FULLM, 3), "bound", np.round(BOUND, 3))
assert all(d < b and f < b for d, f, b in zip(DIAG, FULLM, BOUND))
assert max(FULLM) < 2.05 and DIAG[-1] > 2.8

ALT = ("Means over n = 2, 4, ..., 256 on a logarithmic axis. The dots of the diagonal matrix rise to about 3. The "
       "squares of the full matrix stay below 2.05. A dashed curve for the bound is above all of them and ends at 3.5.")


@figure("p8-mci-diagonal", size=(0.85 * FULL, 1.8), aspect="auto", alt=ALT)
def diagonal(c):
    c.axes(0.5, 8.3, 0, 3.8, xlabel="$n$", ylabel="", xticks=list(range(1, 9)), xticklabels=[str(n) for n in SIZES],
           yticks=[1, 2, 3], origin=(0.5, 0), over=0.15, zero="")
    x = np.linspace(1, 8, 71)
    c.curve([(float(v), math.sqrt(2 * math.log(2 * 2**v))) for v in x], color="ink", width=0.9, dash="dashed")
    for k in range(8):
        c.point((k + 1, DIAG[k]), color="accent", r=2.2)
        p = (k + 1, FULLM[k])
        h, w = 0.083, 0.06
        c.path([(p[0] - w, p[1] - h), (p[0] + w, p[1] - h), (p[0] + w, p[1] + h), (p[0] - w, p[1] + h)], color="ink",
               width=0.8, closed=True)
