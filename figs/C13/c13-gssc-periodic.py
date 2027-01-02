"""C13, Chapter 6, fig:gssc-periodic. The chain on [0, 1] u [2, 3] that jumps from [0, 1] to a uniform point of
[2, 3] and back, from X_0 = 0.5, with numpy's generator with the seed 67. Left: the first 30 steps with the two bands.
Right: the running mean of X_k for n from 1 to 2000 and the limit pi(x) = (1/2)(1/2) + (1/2)(5/2) = 3/2. Checked:
the path alternates between the intervals at every step, and the running mean at n = 2000 lies within four standard
errors of 3/2 (the variance of X under pi is 1/12 + 1 = 13/12, and the path is a sum of two i.i.d. halves)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

rng = np.random.default_rng(67)
N = 2000
X = np.empty(N)
X[0] = 0.5
for k in range(1, N):
    X[k] = 2 + rng.random() if X[k - 1] <= 1 else rng.random()
assert all((X[k] <= 1) != (X[k + 1] <= 1) for k in range(N - 1))
RUN = np.cumsum(X) / np.arange(1, N + 1)
# Given the alternation, the halves are i.i.d. uniform with variance 1/12 each, so Var(mean) = (1/12)/N.
assert abs(RUN[-1] - 1.5) < 4 * math.sqrt(1 / 12 / N)
T = 30

ALT = (f"Two panels. Left: a zigzag path over {T} steps that jumps at every step between a band from 0 to 1 and a "
       f"band from 2 to 3. Right: the running mean of the path over {N} steps on a log scale of time; it starts at 0.5, "
       f"swings between 1 and 1.5 at first, and settles near the dashed line at 1.5, ending at {RUN[-1]:.3f}.")


@figure("c13-gssc-periodic", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, b):
    a.axes(0, T, 0, 3, xlabel="n", ylabel="X_n", xticks=[0, 10, 20, 30], yticks=[0, 1, 2, 3], origin=(0, 0),
           over=0.3)
    a.region([(0, 0), (T, 0), (T, 1), (0, 1)], color="muted")
    a.region([(0, 2), (T, 2), (T, 3), (0, 3)], color="muted")
    a.curve(np.c_[np.arange(T + 1), X[:T + 1]], color="series1", width=style.VECTOR)
    ns = np.unique(np.round(np.logspace(0, math.log10(N), 200)).astype(int))
    b.axes(0, math.log10(N), 0, 2, xlabel=r"\log_{10} n", ylabel="", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1, 1.5, 2],
           origin=(0, 0), over=0.15)
    b.segment((0, 1.5), (math.log10(N), 1.5), color="muted", width=style.CTRL, dash="dashed")
    b.curve([(math.log10(n), float(RUN[n - 1])) for n in ns], color="series1")
