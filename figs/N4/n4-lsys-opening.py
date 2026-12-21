"""N4, Chapter 2, fig:lsys-opening. Two masses coupled by a weak spring trade their motion back and forth.

The system x1'' = -x1 + k (x2 - x1), x2'' = -x2 - k (x2 - x1) with k = 0.1, x1(0) = 1, x2(0) = 0 and both at rest,
written as x' = A x in R^4. The normal modes have the frequencies 1 and sqrt(1 + 2k), so
x1 = cos(delta t) cos(sigma t) and x2 = sin(delta t) sin(sigma t) with delta = (sqrt(1.2) - 1)/2 and
sigma = (sqrt(1.2) + 1)/2. The program computes the solution from e^{tA}, checks it against these formulas, and
draws both positions with the envelopes dashed. The motion passes fully to the second mass at delta t = pi/2.
"""

import math

import numpy as np
from n4kit import linear_orbit

from mhb.figlib import FULL, figure, style

K = 0.1
A = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1 - K, K, 0, 0], [K, -1 - K, 0, 0]], float)
T1 = 70.0
N = 2800
TS = np.linspace(0, T1, N + 1)
X = linear_orbit(A, (1.0, 0.0, 0.0, 0.0), 0.0, T1, N)
D = (math.sqrt(1 + 2 * K) - 1) / 2
S = (math.sqrt(1 + 2 * K) + 1) / 2
assert np.allclose(X[:, 0], np.cos(D * TS) * np.cos(S * TS), atol=1e-8)
assert np.allclose(X[:, 1], np.sin(D * TS) * np.sin(S * TS), atol=1e-8)
T_SWAP = math.pi / 2 / D
assert 32 < T_SWAP < 34

ALT = ("Two stacked plots against time from 0 to 70. Top: the first mass oscillates fast with an amplitude that "
       "shrinks to zero near t = 33 and grows back, inside dashed envelope curves. Bottom: the second mass starts "
       "at rest, its amplitude grows to 1 near t = 33 and shrinks again.")
H_IN = 2.8


@figure("n4-lsys-opening", size=(FULL, H_IN), panels=2, cols=1, aspect="auto", alt=ALT)
def opening(top, bot):
    for c, i, env, lab in ((top, 0, np.cos, "x_1"), (bot, 1, np.sin, "x_2")):
        c.view(-3, T1 + 4, -1.35, 1.45)
        c.axes(0, T1, -1.2, 1.2, xlabel="t", ylabel=lab, xticks=[10, 20, 30, 40, 50, 60], yticks=[-1, 1], halo=True)
        for sg in (1, -1):
            c.curve([(t, sg * env(D * t)) for t in TS[::10]], color="muted", width=style.CTRL, dash="dashed")
        c.curve(list(zip(TS, X[:, i], strict=True)), color="accent", width=style.VECTOR)
