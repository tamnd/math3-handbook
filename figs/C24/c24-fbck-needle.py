"""C24, Chapter 1, fig:fbck-needle. Two controls that differ on a short interval, and their two solutions.

The system is x' = -x + u with x(0) = 1 on [0, 3]. The control u_bar is 0, with the solution e^{-t}. The control
u_eps is 1 on (0.7, 1] and 0 elsewhere. Variation of constants gives x_eps(t) = e^{-t} + e^{-t} (e^{min(t, 1)} -
e^{0.7}) for t >= 0.7. The program checks this formula against Runge-Kutta steps, and the end gap
e^{-3} (e - e^{0.7}) = 0.0351 that the text and the caption name.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T, A, B = 3.0, 0.7, 1.0


def u_eps(t):
    return 1.0 if A < t <= B else 0.0


def x_bar(t):
    return math.exp(-t)


def x_eps(t):
    return math.exp(-t) * (1 + max(0.0, math.exp(min(t, B)) - math.exp(A))) if t > A else math.exp(-t)


def rk4(u, n=30000):
    h, x, t = T / n, 1.0, 0.0
    for _ in range(n):
        m = t + h / 2
        k1 = -x + u(t + 1e-12)
        k2 = -(x + h / 2 * k1) + u(m)
        k3 = -(x + h / 2 * k2) + u(m)
        k4 = -(x + h * k3) + u(t + h)
        x, t = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), t + h
    return x


GAP = math.exp(-T) * (math.e - math.exp(A))
assert abs(x_eps(T) - x_bar(T) - GAP) < 1e-14 and round(GAP, 4) == 0.0351
assert abs(rk4(u_eps) - x_eps(T)) < 1e-6 and abs(rk4(lambda t: 0.0) - x_bar(T)) < 1e-9
TS = np.linspace(0, T, 301)
XB = [(t, x_bar(t)) for t in TS]
XE = [(t, x_eps(t)) for t in np.union1d(TS, [A, B])]
UE = [(0, 0), (A, 0), (A, 1), (B, 1), (B, 0), (T, 0)]
assert all(abs(u_eps(t) - (1 if A < t <= B else 0)) == 0 for t in TS)
assert abs(x_eps(1.0) - 0.6271) < 1e-4 and abs(x_bar(1.0) - 0.3679) < 1e-4

ALT = ("Two panels side by side, both with the time t from 0 to 3 across. Left: the control u_eps, a rectangle of "
       "height 1 over the interval from 0.7 to 1, and the control u_bar, which is 0 and lies on the time axis. Right: "
       "two decaying curves from the height 1. The curve x_bar is e^{-t}. The curve x_eps agrees with it up to "
       "t = 0.7, rises above it on the short interval, and then decays at a small distance above it up to t = 3.")


@figure("c24-fbck-needle", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def needle(left, right):
    left.view(-0.2, 3.5, -0.3, 1.45)
    left.axes(0, 3.0, 0, 1.15, xlabel="t", ylabel="u", xticks=[A, B, 3], xticklabels=["0.7", "1", "3"],
              yticks=[1], over=0.2)
    left.curve(UE, color="accent")
    left.label((B, 1), r"u_\varepsilon", pos="right", gap=3, color="accent")
    left.label((2.2, 0), r"\bar u = 0", pos="above", gap=3)
    right.view(-0.2, 3.5, -0.3, 1.45)
    right.axes(0, 3.0, 0, 1.15, xlabel="t", ylabel="x", xticks=[A, B, 3], xticklabels=["0.7", "1", "3"],
               yticks=[1], over=0.2)
    right.curve(XB, color="ink", width=0.8)
    right.curve(XE, color="accent")
    right.label((B, x_eps(B)), r"x_\varepsilon", pos="above right", gap=3, color="accent")
    right.label((1.5, x_bar(1.5)), r"\bar x", pos="below left", gap=3)
