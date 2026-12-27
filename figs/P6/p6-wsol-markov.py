"""P6, Chapter 6, fig:wsol-markov. A path restarted at a stopping time.

The equation of ex:wsol-scheme-law, dX = sigma(X) dB from 0 with sigma(x) = 1 + min(1, sqrt|x|), by the scheme with
the step 1/512 on [0, 2], with numpy's default generator and the seed 66. The program takes the first path whose
hitting time tau of the level 1 on the grid lies in [0.3, 1], and it sets the value at tau, which passes the level
by less than one step, to 1. The figure shows the path up to tau (thick), the vertical line at
tau (dashed), and after tau six new paths of the scheme from the point (tau, 1) with new increments (thin). By
thm:wsol-strong-markov the law of the path after tau, given the path up to tau, is the solution from X_tau = 1.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _wsol import euler, sqrt_sigma

N, H = 1024, 1 / 512
rng = np.random.default_rng(66)
while True:
    x = euler(lambda v: 0 * v, sqrt_sigma, 0.0, H, math.sqrt(H) * rng.standard_normal((1, N)))[0]
    hit = np.nonzero(x >= 1)[0]
    if len(hit) and 0.3 <= hit[0] * H <= 1:
        break
K = int(hit[0])
TAU = K * H
x[K] = 1.0
AFTER = euler(lambda v: 0 * v, sqrt_sigma, 1.0, H, math.sqrt(H) * rng.standard_normal((6, N - K)))
T = np.arange(N + 1) * H

assert 0.3 <= TAU <= 1 and x[:K].max() < 1 and -2.5 < x[:K].min()
assert -3.5 < AFTER.min() and AFTER.max() < 5.5

ALT = ("A ragged thick path that starts at 0 and first reaches the height 1 at a time tau marked by a dashed vertical "
       "line. From the point at tau and height 1, six thin ragged paths fan out to the end of the time interval at "
       "2.")


@figure("p6-wsol-markov", size=(FULL, 2.3), aspect="auto", alt=ALT)
def markov(c):
    lo, hi = math.floor(min(x[:K].min(), AFTER.min())), math.ceil(AFTER.max())
    c.axes(0, 2, lo, hi, xlabel="t", ylabel="X_t", xticks=[1, 2], yticks=[v for v in range(lo, hi + 1) if v],
           over=0.08, origin=(0, lo), zero="")
    c.path([(0, 0), (2, 0)], color="muted", width=0.3)
    c.path([(0, 1), (2, 1)], color="muted", width=0.3, dash="dotted")
    c.path([(TAU, lo), (TAU, hi)], color="muted", width=0.4, dash="dashed")
    c.label((TAU, lo), "\\tau", pos="below right", size="scriptsize")
    for row in AFTER:
        c.curve([(round(float(t), 4), round(float(y), 3)) for t, y in zip(T[K:], row)], color="series2", width=0.3)
    c.curve([(round(float(t), 4), round(float(y), 3)) for t, y in zip(T[:K + 1], x[:K + 1])], color="series1",
            width=0.8)
