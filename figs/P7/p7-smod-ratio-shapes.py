"""P7, Chapter 1, fig:smod-ratio-shapes. Likelihood functions of four samples of size 3 with the mean 1.

Each curve is divided by its maximum on a grid. For the laws N(theta, 1) all four curves agree. For the Cauchy laws only
the two samples with the same ordered values agree. The program checks both statements.
"""

import numpy as np

from mhb.figlib import FULL, figure

SAMPLES = [(-2, 1, 4), (4, -2, 1), (0, 1, 2), (-1, 0, 4)]
assert all(abs(sum(s) / 3 - 1) < 1e-12 for s in SAMPLES)
T = np.linspace(-3.5, 5.5, 361)


def normal(s):
    l = -0.5 * sum((x - T) ** 2 for x in s)
    return np.exp(l - l.max())


def cauchy(s):
    l = -sum(np.log1p((x - T) ** 2) for x in s)
    return np.exp(l - l.max())


N, C = [normal(s) for s in SAMPLES], [cauchy(s) for s in SAMPLES]
assert all(np.max(np.abs(n - N[0])) < 1e-12 for n in N)
assert np.max(np.abs(C[0] - C[1])) < 1e-12
assert min(np.max(np.abs(C[i] - C[j])) for i, j in ((0, 2), (0, 3), (2, 3))) > 0.2

ALT = ("(a) One bell-shaped curve with its top at 1, which is the curve of all four samples. (b) Three different curves. The curve of "
       "the samples with the values -2, 1 and 4 is wide with a top at 1 and long shoulders, the curve of the sample 0, 1, "
       "2 is narrow with a top at 1, and the curve of the sample -1, 0, 4 has its top to the left of 1.")


@figure("p7-smod-ratio-shapes", size=(0.95 * FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def shapes(a, b):
    for p in (a, b):
        p.axes(-3.5, 5.5, 0, 1.08, xlabel="\\theta", ylabel="", xticks=[-2, 1, 4], origin=(-3.5, 0), yticks=[1],
               zero="", over=0.06)
    a.curve(list(zip(T, N[0])), color="accent", width=1.4)
    a.caption = "normal laws"
    b.curve(list(zip(T, C[0])), color="accent", width=1.4)
    b.curve(list(zip(T, C[2])), color="ink", width=1.0)
    b.curve(list(zip(T, C[3])), color="ink", width=1.0, dash="dashed")
    b.caption = "Cauchy laws"
