"""P6, Chapter 4, fig:bdg-clock. The bracket of the martingale of fig:bdg-time-change and its right inverse.

The same path as fig:bdg-time-change: numpy's default generator with the seed 5, 2000 steps on [0, 1], H = 1 + B^2
outside [0.4, 0.6) and H = 0 inside. (a) The bracket <M>_t = int H^2 ds, flat on [0.4, 0.6]. (b) The clock
tau_s = inf{t : <M>_t > s}, which jumps from 0.4 to 0.6 at s = <M>_{0.4}; the open dot is the left limit and the full
dot the value.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import paths, thin

T = np.linspace(0, 1, 2001)
B = paths(np.random.default_rng(5), 1, 2000, 1.0)[0]
LEFT = np.round(T[:-1], 9)
H = np.where((LEFT >= 0.4) & (LEFT < 0.6), 0.0, 1 + B[:-1] ** 2)
Q = np.concatenate([[0.0], np.cumsum(H * H / 2000)])
S0 = float(Q[800])

assert np.all(Q[800:1201] == Q[800]) and 0.4 < S0 < 0.55 and 1.6 < Q[-1] < 1.8

ALT = ("Two panels. The first one shows an increasing curve against the time from 0 to 1. It rises to about 0.48 "
       "at the time 0.4, stays flat until 0.6, and then rises again to about 1.7. The second one shows the inverse "
       "curve against s. It rises to 0.4 at s about 0.48, jumps there from an open dot at 0.4 to a full dot at 0.6, "
       "and rises again to 1.")


@figure("p6-bdg-clock", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def clock(a, b):
    a.axes(0, 1, 0, 1.8, xlabel="t", ylabel="", xticks=[0.4, 0.6, 1], yticks=[0.5, 1, 1.5], over=0.06)
    a.curve(thin(T, Q, 300), color="series1", width=0.7)
    a.path([(0.4, 0), (0.4, S0)], color="muted", width=0.3, dash="dotted")
    a.path([(0.6, 0), (0.6, S0)], color="muted", width=0.3, dash="dotted")
    b.axes(0, 1.8, 0, 1, xlabel="s", ylabel="", xticks=[0.5, 1, 1.5], yticks=[0.4, 0.6, 1], over=0.1)
    b.curve([(round(float(q), 4), round(float(t), 4)) for q, t in zip(Q[:801:4], T[:801:4])], color="series1",
            width=0.7)
    b.curve([(round(float(q), 4), round(float(t), 4)) for q, t in zip(Q[1200::4], T[1200::4])], color="series1",
            width=0.7)
    b.path([(S0, 0.4), (S0, 0.6)], color="muted", width=0.3, dash="dotted")
    b.point((S0, 0.4), hollow=True, color="series1", r=1.4)
    b.point((S0, 0.6), color="series1", r=1.4)
