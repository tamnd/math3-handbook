"""P6, Chapter 4, fig:bdg-time-change. A continuous martingale read on its own clock.

One Brownian path on [0, 1] with 2000 steps from numpy's default generator with the seed 5, and M = int H dB by left
sums with H = 1 + B^2 outside [0.4, 0.6) and H = 0 inside. (a) M against t, with [0.4, 0.6] shaded. (b) The same values
against the bracket <M>_t = int H^2 ds, the path W of the theorem of Dambis, Dubins and Schwarz. The program checks
that M is constant on [0.4, 0.6].
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import paths, thin

T = np.linspace(0, 1, 2001)
B = paths(np.random.default_rng(5), 1, 2000, 1.0)[0]
LEFT = np.round(T[:-1], 9)
H = np.where((LEFT >= 0.4) & (LEFT < 0.6), 0.0, 1 + B[:-1] ** 2)
M = np.concatenate([[0.0], np.cumsum(H * np.diff(B))])
Q = np.concatenate([[0.0], np.cumsum(H * H / 2000)])

assert np.all(M[800:1201] == M[800]) and np.all(Q[800:1201] == Q[800])
assert -0.8 < M.min() and M.max() < 1.0 and 0.4 < Q[800] < 0.55 and 1.6 < Q[-1] < 1.8

ALT = ("Two panels. The first one shows a ragged path against the time from 0 to 1. It is flat over a shaded strip "
       "from 0.4 to 0.6, it peaks near 0.9 just before the time 0.95, and it ends near 0.3. The second one shows the same values against the bracket, which runs "
       "from 0 to about 1.7. Here the flat piece is gone, and the path looks like an ordinary Brownian path.")


@figure("p6-bdg-time-change", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def time_change(a, b):
    a.axes(0, 1, -0.8, 1.0, xlabel="t", ylabel="M_t", xticks=[0.4, 0.6, 1], yticks=[-0.5, 0.5, 1], over=0.06,
           origin=(0, -0.8), zero="")
    a.region([(0.4, -0.8), (0.6, -0.8), (0.6, 1.0), (0.4, 1.0)], color="muted", k=0.85)
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, M, 300), color="series1", width=0.5)
    b.axes(0, 1.8, -0.8, 1.0, xlabel="s", ylabel="W_s", xticks=[0.5, 1, 1.5], yticks=[-0.5, 0.5, 1], over=0.1,
           origin=(0, -0.8), zero="")
    b.path([(0, 0), (1.8, 0)], color="muted", width=0.3)
    b.curve(thin(Q, M, 300), color="series1", width=0.5)
