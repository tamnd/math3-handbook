"""P3, Chapter 11, fig:mconv-upcrossings. The buy-low strategy on a fair walk, with a = -2 and b = 2.

numpy seed 10 draws a fair walk X_0 = 0, ..., X_200. The trader buys at a time sigma_j when X <= a and sells at the
first later time tau_j when X >= b, so H_k = 1 for sigma_j < k <= tau_j. Panel (a) draws the path with the holding
stretches shaded and the levels a and b. Panel (b) draws the gain (H . X)_n and the bound (b - a) U_n - (X_n - a)^-
of eq:mconv-strategy. The program checks the bound at each n and that the path makes at least two upcrossings.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(10)
N, A, B = 200, -2, 2
X = np.concatenate([[0], np.cumsum(rng.choice([-1, 1], size=N))])
H = np.zeros(N + 1, dtype=int)
U = np.zeros(N + 1, dtype=int)
STRETCH = []
holding, start = False, None
for k in range(1, N + 1):
    H[k] = 1 if holding else 0
    U[k] = U[k - 1]
    if not holding and X[k] <= A:
        holding, start = True, k
    elif holding and X[k] >= B:
        holding = False
        U[k] += 1
        STRETCH.append((start, k))
if holding:
    STRETCH.append((start, N))
GAIN = np.concatenate([[0], np.cumsum(H[1:] * np.diff(X))])
BOUND = (B - A) * U - np.maximum(A - X, 0)
assert (GAIN >= BOUND).all() and U[-1] >= 2
LO, HI = int(X.min()) - 1, int(X.max()) + 1
GLO, GHI = int(BOUND.min()) - 1, int(GAIN.max()) + 2

ALT = ("Two panels. (a) A jagged walk with two dashed levels at -2 and 2. Shaded bands mark the stretches from a dip "
       "below -2 to the next rise to 2. (b) Two step curves that rise together. The thick gain curve stays above the "
       "thin bound curve.")


@figure("p3-mconv-upcrossings", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def upcrossings(a, b):
    a.axes(0, 2, LO, HI, xlabel="n", ylabel="X_n", xticks=[0.5, 1, 1.5, 2],
           xticklabels=["50", "100", "150", "200"], yticks=[A, B], over=0.1, origin=(0, LO), zero="")
    for s, t in STRETCH:
        a.region([(s / 100, LO), (t / 100, LO), (t / 100, HI), (s / 100, HI)], color="series2")
    for lev in (A, B):
        a.segment((0, lev), (2, lev), color="muted", width=0.5, dash="dashed")
    a.curve([(k / 100, float(X[k])) for k in range(N + 1)], color="series1", width=0.6)
    a.caption = r"the path and the holding times"
    b.axes(0, 2, GLO, GHI, xlabel="n", ylabel="", xticks=[0.5, 1, 1.5, 2],
           xticklabels=["50", "100", "150", "200"], over=0.1, origin=(0, GLO), zero="")
    b.curve([(k / 100, float(GAIN[k])) for k in range(N + 1)], color="series1", width=1.1)
    b.curve([(k / 100, float(BOUND[k])) for k in range(N + 1)], color="series2", width=0.5)
    b.label((1.95, float(GAIN[-1])), r"(H \cdot X)_n", pos="above left", size="footnotesize", color="series1")
    b.caption = r"the gain and the bound"
