"""N7, Chapter 10, fig:cst-green. The Green's function of -y'' + y on [0, 1] with y(0) = y(1) = 0.

G(t, s) = sinh(min(t, s)) sinh(1 - max(t, s)) / sinh 1. The program checks that G is symmetric, vanishes at t = 0
and t = 1, solves -y'' + y = 0 away from t = s (by second differences), and that its slope drops by 1 at t = s. It
also checks that the eigenvalue equation T_G sin(pi t) = sin(pi t)/(1 + pi^2) holds by the trapezoid rule.
"""

import math

import numpy as np

from mhb.figlib import figure

SH = math.sinh(1)


def green(t, s):
    return math.sinh(min(t, s)) * math.sinh(1 - max(t, s)) / SH


H = 1e-5
for s in (0.25, 0.5, 0.75):
    assert abs(green(0, s)) < 1e-15 and abs(green(1, s)) < 1e-15
    assert abs(green(0.3, s) - green(s, 0.3)) < 1e-15
    for t in np.linspace(0.02, 0.98, 49):
        if abs(t - s) > 0.01:
            d2 = (green(t + H, s) - 2 * green(t, s) + green(t - H, s)) / H ** 2
            assert abs(-d2 + green(t, s)) < 1e-4
    left = (green(s, s) - green(s - H, s)) / H
    right = (green(s + H, s) - green(s, s)) / H
    assert abs((left - right) - 1) < 1e-4
N = 4000
TS = np.linspace(0, 1, N + 1)
WT = np.full(N + 1, 1 / N)
WT[0] = WT[-1] = 1 / (2 * N)
G = np.array([[green(t, s) for s in TS[::10]] for t in TS[::10]])
W10 = np.full(len(TS[::10]), 10 / N)
W10[0] = W10[-1] = 5 / N
U = np.sin(math.pi * TS[::10])
assert np.max(np.abs(G @ (W10 * U) - U / (1 + math.pi ** 2))) < 1e-4

ALT = ("On the interval from 0 to 1, three solid tents for s = 0.25, 0.5 and 0.75. Each starts at 0, rises along a "
       "slightly curved side to a corner at t = s, and falls along a curved side to 0 at t = 1. The middle tent "
       "reaches about 0.23. A dashed tent with straight sides, the kernel of K for s = 0.5, reaches 0.25 at the "
       "middle, a little above the solid one.")

SS = [0.25, 0.5, 0.75]


@figure("n7-cst-green", size=(3.4, 2.0), aspect="auto", alt=ALT)
def green_figure(c):
    c.axes(0, 1.08, 0, 0.28, xlabel="t", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.1, 0.2], over=0.02)
    for s in SS:
        c.function(lambda t, s=s: green(t, s), 0, 1, n=400, color="accent", width=1.1)
    c.curve([(0, 0), (0.5, 0.25), (1, 0)], color="ink", width=0.8, dash="dashed")
    for s in SS:
        c.label((s, green(s, s)), f"s = {s:g}", pos="below" if s == 0.5 else "above", size="scriptsize",
                color="accent", gap=3)
