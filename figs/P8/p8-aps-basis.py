"""P8, Chapter 11, fig:aps-basis. The error for N = 5n samples of the scaled basis vector and of a Gaussian vector.

For the scaled basis the error is the largest value of |n N_j/N - 1|, where N_j counts the value j in the sample. The
program computes means over 20 samples with a fixed seed, for n from 10 to 10^6. For the Gaussian vector it computes the
eigenvalues, for n from 10 to 1000. It checks that the first mean grows from below 0.9 to above 2.7 and that the second one stays
below 2/sqrt(5) + 1/5 = 1.09.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(12)
TIMES, RUNS = 5, 20
LIMIT = 2 / math.sqrt(TIMES) + 1 / TIMES
assert math.isclose(LIMIT, 1.09, abs_tol=0.005)
BASIS, GAUSS = [], []
for k in range(4, 25):
    n = round(10 ** (k / 4))
    errors = [np.abs(np.bincount(rng.integers(0, n, TIMES * n), minlength=n) / TIMES - 1).max() for _ in range(RUNS)]
    BASIS.append((k / 4, float(np.mean(errors))))
for k in range(4, 13):
    n = round(10 ** (k / 4))
    errors = []
    for _ in range(RUNS):
        x = rng.standard_normal((TIMES * n, n))
        w = np.linalg.eigvalsh(x.T @ x / (TIMES * n))
        errors.append(max(w[-1] - 1, 1 - w[0]))
    GAUSS.append((k / 4, float(np.mean(errors))))
print("basis", BASIS[0], BASIS[-1], "gauss", GAUSS[0], GAUSS[-1])
assert BASIS[0][1] < 0.9 and BASIS[-1][1] > 2.7
assert all(v < LIMIT for _, v in GAUSS)

ALT = ("A solid line rises from about 0.8 at n = 10 to about 2.8 at n = 1,000,000. A dashed line from n = 10 to n = 1,000 "
       "rises a little and stays just below a dotted horizontal line at the height 1.09.")


@figure("p8-aps-basis", size=(0.75 * FULL, 1.8), aspect="auto", alt=ALT)
def basis(c):
    c.axes(1, 6.1, 0, 3.4, xlabel="n", ylabel=r"\lVert \Sigma_N - I \rVert", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[1, 2, 3], origin=(1, 0), over=0.06, zero="")
    c.segment((1, LIMIT), (6.1, LIMIT), color="ink", width=0.8, dash="dotted")
    c.curve(BASIS, color="accent", width=1.2)
    c.curve(GAUSS, color="ink", width=1.0, dash="dashed")
