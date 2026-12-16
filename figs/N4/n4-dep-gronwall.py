"""N4, Chapter 4, fig:dep-gronwall. A function under the Grönwall bound.

The function u(t) = exp(t/2 + sin(4t)/8) has u' = g u with g(t) = (1 + cos 4t)/2 in [0, 1], so u' <= u and
u(t) = 1 + int_0^t g u <= 1 + int_0^t u. So u satisfies the hypothesis of Grönwall's inequality with C = 1 and
L = 1, and the theorem gives u(t) <= e^t. The figure draws u, the right side U(t) = 1 + int_0^t u of the
hypothesis (by the trapezoidal rule on 2000 pieces) and the bound e^t on [0, 2]. The program checks
u <= U <= e^t on the grid, with U - u > 0.3 at t = 2.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style

T = np.linspace(0, 2, 2001)
U_ = np.exp(T / 2 + np.sin(4 * T) / 8)
G = (1 + np.cos(4 * T)) / 2
DU = np.gradient(U_, T)
assert np.max(np.abs(DU[1:-1] - (G * U_)[1:-1])) < 1e-4
BIG = 1 + np.concatenate([[0], np.cumsum((U_[1:] + U_[:-1]) / 2 * np.diff(T))])
assert np.all(U_ <= BIG + 1e-9) and np.all(BIG <= np.exp(T) + 1e-9)
assert BIG[-1] - U_[-1] > 0.3

ALT = ("Three increasing curves from the point (0, 1) to the time 2. The lowest, solid, rises in waves to about 3. "
       "Above it a dashed curve rises smoothly to about 4.4. The top curve is the exponential, which reaches about "
       "7.4 at the time 2.")
H_IN = 2.4


@figure("n4-dep-gronwall", size=(HALF, H_IN), aspect="auto", alt=ALT)
def gronwall(c):
    c.view(-0.25, 2.45, -0.6, 8.3)
    c.axes(0, 2.05, 0, 7.6, xlabel="t", ylabel="", xticks=[1, 2], yticks=[1, 2, 3, 4, 5, 6, 7])
    c.path([(float(t), float(v)) for t, v in zip(T, np.exp(T))], color="accent", width=style.VECTOR)
    c.path([(float(t), float(v)) for t, v in zip(T, BIG)], color="muted", width=style.VECTOR, dash="dashed")
    c.curve([(float(t), float(v)) for t, v in zip(T, U_)], color="ink")
    c.label((2, math.e ** 2), r"e^{t}", pos="left", color="accent", size="footnotesize", gap=4)
    c.label((2, float(BIG[-1])), r"U", pos="right", color="muted", size="footnotesize")
    c.label((2, float(U_[-1])), r"u", pos="right", size="footnotesize")
