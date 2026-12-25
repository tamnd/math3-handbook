"""P6, Chapter 1, fig:qvs-localizing. A Brownian path M on [0, 6], the first times T_1 < T_2 < T_3 at which |M|
reaches 1, 2 and 3, and the stopped path M^{T_2}.

The path has a step 1/400, and the seed is the first one from 1 for which T_3 < 4.5 and the path stays inside
(-1.85, 1.85) before T_2, so that it does not seem to touch the level -2 or 2 before T_2. The program checks the order of
the three times and that the stopped path is constant after T_2.
"""

import numpy as np
from _qvs import thin, walk

from mhb.figlib import FULL, figure

H, END = 1 / 400, 6.0
N = int(END / H)
T = H * np.arange(N + 1)


def first(b, level):
    hit = np.abs(b) >= level
    return int(np.argmax(hit)) if hit.any() else None


SEED = 1
while True:
    M = walk(np.random.default_rng(SEED), N, H)
    K = [first(M, a) for a in (1, 2, 3)]
    if (K[2] is not None and T[K[2]] < 4.5 and np.abs(M).max() < 3.6
            and M[:K[1]].min() > -1.85 and M[:K[1]].max() < 1.85):
        break
    SEED += 1
assert K[0] < K[1] < K[2]
STOP = np.where(np.arange(N + 1) <= K[1], M, M[K[1]])
assert np.all(STOP[K[1]:] == M[K[1]]) and abs(abs(M[K[1]]) - 2) < 0.1

ALT = ("A ragged path that starts at 0 at the time 0, with dotted horizontal lines at the heights 1, 2, 3 and -1, -2, "
       "-3. Dots mark the first times T_1, T_2, T_3 at which the path is at the distance 1, 2 and 3 from 0, labelled "
       "on the time axis. The path is solid up to T_2 and then continues as a solid flat line at its value at T_2, "
       "while the rest of the path after T_2 is dashed.")


@figure("p6-qvs-localizing", size=(FULL, 2.3), aspect="auto", alt=ALT)
def localizing(c):
    c.axes(0, END + 0.1, -3.6, 3.6, xlabel="t", ylabel="M_t", xticks=[float(T[k]) for k in K],
           xticklabels=["T_1", "T_2", "T_3"], yticks=[-3, -2, -1, 1, 2, 3], over=0.15, zero="", halo=True)
    for a in (1, 2, 3, -1, -2, -3):
        c.path([(0, a), (END, a)], color="muted", width=0.4, dash="dotted")
    c.curve(thin(T[K[1]:], M[K[1]:], cols=300), color="series2", width=0.5, dash="dashed")
    c.curve(thin(T[:K[1] + 1], M[:K[1] + 1], cols=200), color="series1", width=0.8)
    c.path([(float(T[K[1]]), float(M[K[1]])), (END, float(M[K[1]]))], color="series1", width=0.8)
    for k in K:
        c.point((float(T[k]), float(M[k])), color="ink", r=1.7)
