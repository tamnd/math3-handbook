"""P8, Chapter 7, fig:mci-product. The error of a sampled product B B^T against the size of the sample.

The matrix B is 100 x 2,000 with the squares of its singular values proportional to 0.8^k, so that the effective rank
of B B^T is 5. The program samples columns with the probabilities |b_k|^2 / |B|_F^2, 20 samples for each N, and
compares the mean error in the operator norm with the bound of prop:mci-product. It checks the numbers of
ex:mci-columns.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ROWS, COLS, DRAWS = 100, 2000, 20
rng = np.random.default_rng(10)
u = np.linalg.qr(rng.standard_normal((ROWS, ROWS)))[0]
v = np.linalg.qr(rng.standard_normal((COLS, ROWS)))[0]
B = (u * np.sqrt(0.8 ** np.arange(ROWS))) @ v.T
FROB = np.sum(B * B)
assert math.isclose(np.linalg.norm(B, 2), 1, rel_tol=1e-9)
assert math.isclose(FROB, 5, rel_tol=1e-6)
PROB = np.sum(B * B, axis=0) / FROB
SIZES = [100 * 2**k for k in range(8)]
ERR = []
for n in SIZES:
    total = 0.0
    for _ in range(DRAWS):
        part = B[:, rng.choice(COLS, size=n, p=PROB)]
        w = np.sum(part * part, axis=0)
        total += np.abs(np.linalg.eigvalsh(FROB / n * (part / w) @ part.T - B @ B.T)).max()
    ERR.append(total / DRAWS)
L = math.log(2 * ROWS)


def bound(n, r=5):
    return math.sqrt(4 * r * L / n) + 2 * r * L / (3 * n)


assert np.allclose([math.sqrt(4 * 5 * L / 1000), 2 * 5 * L / 3000, bound(1000)], [0.326, 0.018, 0.343], atol=6e-4)
RATIO = [bound(n) / e for n, e in zip(SIZES, ERR)]
assert min(RATIO) > 3.8 and max(RATIO) < 4.4
print("errors", np.round(ERR, 4), "ratio", np.round(RATIO, 2))

ALT = ("Eight dots over N from 100 to 12,800, both axes logarithmic, fall along a line of slope -1/2. A dashed line "
       "for the bound runs above them and nearly parallel.")


@figure("p8-mci-product", size=(0.85 * FULL, 1.8), aspect="auto", alt=ALT)
def product(c):
    lo, hi = -7.0, 1.0
    c.axes(-0.3, 7.3, lo, hi, xlabel="$N$", ylabel="", xticks=list(range(8)), xticklabels=[str(n) for n in SIZES],
           yticks=[math.log2(y) for y in (0.01, 0.1, 1)], yticklabels=["0.01", "0.1", "1"], origin=(-0.3, lo), over=0.15,
           zero="")
    x = np.linspace(-0.2, 7.2, 75)
    c.curve([(float(t), math.log2(bound(100 * 2**t))) for t in x if math.log2(bound(100 * 2**t)) <= hi], color="ink",
            width=0.9, dash="dashed")
    for k, e in enumerate(ERR):
        c.point((k, math.log2(e)), color="accent", r=2.0)
