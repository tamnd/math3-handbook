"""P4, Chapter 13, fig:dnsk-bridge. The uniform empirical process of 1000 points and a Brownian bridge.

Seed 17: first the points, then the normal increments of the bridge on the grid k/1000.
"""

import numpy as np
from _dnsk import rescaled, thin

from mhb.figlib import FULL, figure

N, A = 1000, 1.358
rng = np.random.default_rng(17)
U = np.sort(rng.random(N))
T = np.concatenate([[0.0], np.repeat(U, 2), [1.0]])
F = np.concatenate([[0.0], np.stack([np.arange(N), np.arange(1, N + 1)], axis=1).ravel() / N, [1.0]])
P = np.sqrt(N) * (F - T)
W = rescaled(rng.standard_normal(N))
G = np.arange(N + 1) / N
X = W - G * W[-1]
assert max(abs(P).max(), abs(X).max()) < A

ALT = ("Two panels with a ragged path each, from 0 at the time 0 to 0 at the time 1. Both stay between two dotted lines "
       "near 1.36 and -1.36. The two paths have different forms and the same kind of roughness.")


@figure("p4-dnsk-bridge", size=(FULL, 2.0), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    for c, t, y, col in ((a, T, P, "series1"), (b, G, X, "series2")):
        c.axes(0, 1, -1.5, 1.5, xlabel="t", ylabel="", xticks=[1], yticks=[-1, 1], over=0.06, zero="", halo=True)
        for s in (A, -A):
            c.path([(0, s), (1, s)], color="muted", width=0.8, dash="dotted")
        c.curve(thin(t, y, 330), color=col, width=0.5)
    a.caption = "1000 uniform points"
    b.caption = "Brownian bridge"
