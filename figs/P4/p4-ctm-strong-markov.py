"""P4, Chapter 12, fig:ctm-strong-markov. A path up to T_1 and three independent continuations.

The mesh is 1/1024. The generator of seed 162 gives the path and then the three continuations of the length 0.8. The
program checks the time T_1 and the order of the end values.
"""

import numpy as np
from _ctm import thin, walk

from mhb.figlib import FULL, figure

H, N = 1 / 1024, 819
rng = np.random.default_rng(162)
B = walk(rng, 1024, H)
K = int(np.argmax(B >= 1))
W = [walk(rng, N, H) for _ in range(3)]
ENDS = sorted(float(w[-1]) for w in W)
assert abs(K * H - 0.523) < 1e-3 and max(abs(e - v) for e, v in zip(ENDS, (-1.30, 0.35, 0.89))) < 0.006

ALT = ("Two panels. In panel a a ragged path starts at 0 and comes to the height 1 for the first time a little after "
       "the time one half, at a dot. From there three paths in three colours go on. In panel b the same three paths "
       "start together at 0.")


@figure("p4-ctm-strong-markov", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def strong(a, b):
    t1 = K * H
    a.axes(0, 1.35, -0.7, 2.4, xlabel="t", ylabel="B_t", xticks=[1], yticks=[1, 2], over=0.08, zero="", halo=True)
    b.axes(0, 0.85, -1.7, 1.4, xlabel="t", ylabel="W_t", xticks=[0.5], yticks=[-1, 0, 1], over=0.05, zero="",
           origin=(0, -1.7))
    b.path([(0, 0), (0.85, 0)], color="muted", width=0.4)
    a.path([(0, 1), (1.35, 1)], color="muted", width=0.4)
    a.path([(t1, 0), (t1, 1)], color="muted", width=0.5, dash="dashed")
    a.curve(thin(H * np.arange(K + 1), np.minimum(B[:K + 1], 1), 220), color="ink", width=0.6)
    for w, col in zip(W, ("series1", "series2", "series3")):
        t = H * np.arange(N + 1)
        a.curve(thin(t1 + t, 1 + w, 220), color=col, width=0.5)
        b.curve(thin(t, w, 220), color=col, width=0.5)
    a.point((t1, 1), color="ink", r=1.8)
    a.label((t1, 0), "T_1", pos="below", size="footnotesize", halo=True)
    b.point((0, 0), color="ink", r=1.8)
