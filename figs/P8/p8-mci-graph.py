"""P8, Chapter 7, fig:mci-graph. The distance of the adjacency matrix of G(400, p) from its mean.

For the expected degrees d = 2, 4, ..., 128 the program draws 20 graphs G(400, p) with p = d/399 and a fixed seed and
computes the mean of the norm of A - EA, divided by d. It checks that the bound for the mean with sigma^2 = d and M = 1
is above the means.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIM, DRAWS = 400, 20
DEG = [2**k for k in range(1, 8)]
rng = np.random.default_rng(9)
MEANS = []
for d in DEG:
    p = d / (DIM - 1)
    total = 0.0
    for _ in range(DRAWS):
        a = np.triu(rng.random((DIM, DIM)) < p, 1).astype(float)
        a += a.T
        total += np.abs(np.linalg.eigvalsh(a - p * (1 - np.eye(DIM)))).max()
    MEANS.append(total / DRAWS / d)
L = math.log(2 * DIM)


def bound(d):
    return (math.sqrt(2 * d * L) + L / 3) / d


print("means", np.round(MEANS, 3), "2/sqrt d", np.round([2 / math.sqrt(d) for d in DEG], 3),
      "bound", np.round([bound(d) for d in DEG], 3))
assert all(2 * m < bound(d) < 2.4 * m for m, d in zip(MEANS, DEG))

ALT = ("Seven dots over the degrees 2 to 128 on a logarithmic axis fall from about 1.6 to 0.15. A solid curve, 2 over "
       "the root of d, runs close to the dots from d = 8 on. A dashed curve, the bound, is above them and leaves the "
       "picture on the left.")


@figure("p8-mci-graph", size=(0.85 * FULL, 1.8), aspect="auto", alt=ALT)
def graph(c):
    top = 3.0
    c.axes(0.7, 7.2, 0, top, xlabel="$d$", ylabel="", xticks=list(range(1, 8)), xticklabels=[str(d) for d in DEG],
           yticks=[1, 2, 3], origin=(0.7, 0), over=0.12, zero="")
    x = np.linspace(0.9, 7.1, 125)
    c.curve([(float(v), 2 / math.sqrt(2**v)) for v in x], color="accent", width=1.2)
    c.curve([(float(v), bound(2**v)) for v in x if bound(2**v) <= top], color="ink", width=0.9, dash="dashed")
    for k in range(7):
        c.point((k + 1, MEANS[k]), color="ink", r=2.0)
