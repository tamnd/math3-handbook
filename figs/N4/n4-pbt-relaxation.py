"""N4, Chapter 12, fig:pbt-relaxation. The van der Pol equation with mu = 10 in the variables x and w = y/mu of the
Lienard plane: x' = mu (w - F(x)), w' = -x/mu with F(x) = x^3/3 - x.

The cycle is the fixed point of the return map to the positive x axis (pbtkit.cycle, rk4 with h = 0.002, so mu h =
0.02). The program checks the period 19.08 to two places, compares it with the leading term (3 - 2 ln 2) mu = 16.14
and with the two-term value 19.4, and checks that the amplitude max |x| lies within 0.03 of 2. Panel (b) shows x(t)
over two periods from the point where the cycle crosses the positive x axis.
"""

import math

import numpy as np
from n4kit import frame
from pbtkit import cycle, solve

from mhb.figlib import WIDE, figure, style

MU = 10.0


def rel(p):
    x, w = p
    return np.array([MU * (w - (x ** 3 / 3 - x)), -x / MU])


S, T, CYC = cycle(rel, (0, 0), (1, 0), 1.9, 2.1, 0.002)
assert abs(T - 19.08) < 0.01, T
assert abs((3 - 2 * math.log(2)) * MU - 16.14) < 0.01
assert abs((3 - 2 * math.log(2)) * MU + 7.014 * MU ** (-1 / 3) - 19.4) < 0.05
assert abs(np.abs(CYC[:, 0]).max() - 2.0) < 0.03, np.abs(CYC[:, 0]).max()
N = 20000
XT = solve(rel, (S, 0.0), 2 * T, N)
TS = np.linspace(0, 2 * T, N + 1)
BOX = (-2.6, 2.6, -1.1, 1.1)
XS = np.linspace(-2.3, 2.3, 200)

ALT = ("Two panels. Left: a dashed S-shaped cubic and an accent closed loop that follows its two outer branches and "
       "jumps horizontally across at the two knees. Right: a graph of x against t over two periods; x decreases "
       "slowly, drops quickly from about 1 to about -2, rises slowly and jumps back up, like a square wave with "
       "slanted tops.")


@figure("n4-pbt-relaxation", size=(WIDE, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def relaxation(a, b):
    frame(a, *BOX)
    a.caption = "the cycle"
    a.path([(float(x), float(x ** 3 / 3 - x)) for x in XS], color="muted", width=style.CTRL, dash="dashed")
    a.path([tuple(map(float, p)) for p in CYC[::10]], color="accent", width=style.CURVE, closed=True)
    a.label((2.45, 0.0), "x", pos="above", size="footnotesize")
    a.label((0.0, 1.05), "w", pos="right", size="footnotesize")
    b.view(-1.0, 2 * T + 1.0, -2.6, 2.6)
    b.axes(0, 2 * T + 0.5, -2.4, 2.4, xlabel="t", ylabel="x", xticks=[10, 20, 30], yticks=[-2, 2], zero="0")
    b.path([(float(t), float(x)) for t, x in zip(TS[::20], XT[::20, 0])], color="accent", width=style.CURVE)
    b.caption = "the solution"
