"""P3, Chapter 13, fig:brown-reflection. The reflection principle for a simple random walk.

numpy seed 7. The program draws walks of 30 steps until one reaches the level a = 4 at a time T between 8 and 20 and
ends at or below 2. It draws the walk, the level a, and the walk reflected in the level after T, which ends at 2a - S_30.
The program checks that the reflected walk agrees with the walk up to T and that its end is 2a - S_30.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(7)
N, A = 30, 4
while True:
    S = np.concatenate([[0], np.cumsum(rng.choice([-1, 1], size=N))])
    hit = np.flatnonzero(S == A)
    if len(hit) and 8 <= hit[0] <= 20 and S[-1] <= 2:
        T = int(hit[0])
        break
R = S.copy()
R[T:] = 2 * A - S[T:]
assert np.array_equal(R[: T + 1], S[: T + 1]) and R[-1] == 2 * A - S[-1]
K = np.arange(N + 1)
LO, HI = min(int(S.min()), 0) - 1, int(R.max()) + 1

ALT = ("A random walk of 30 steps drawn as a broken line that climbs to the dashed level 4 and later comes down. "
       "After its first visit to the level a second broken line, its mirror image in the level, goes up instead.")


@figure("p3-brown-reflection", size=(4.25, 2.2), aspect="auto", alt=ALT)
def reflection(a):
    a.axes(0, N, LO, HI, xlabel="k", ylabel="S_k", xticks=[10, 20], yticks=[-2, 2, 6, 8], over=1.5)
    a.helper((0, A), (N, A))
    a.label((0, A), "a", pos="left", size="footnotesize")
    a.curve(list(zip(K[T:], R[T:])), color="series2", width=0.8, dash="dashed")
    a.curve(list(zip(K, S)), color="series1", width=0.8)
    a.point((T, A), label="T", pos="above left", r=1.4)
    a.point((N, int(S[-1])), label="S_n", pos="above right", color="series1", r=1.4)
    a.point((N, int(R[-1])), label="2a - S_n", pos="right", color="series2", r=1.4)
