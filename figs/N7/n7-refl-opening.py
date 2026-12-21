"""N7, Chapter 6, fig:refl-opening. The function f(t) = 1 - 2t of L^3[0, 1] and the function of L^{3/2} that norms it.

Hoelder's inequality bounds int f g by ||f||_3 = 4^{-1/3} when ||g||_{3/2} <= 1. The norming function
g = 4^{2/3} f |f| has ||g||_{3/2} = 1 and int f g = 4^{-1/3}, while g = sgn f gives int |f| = 1/2. The program checks
the norms and the integrals with the midpoint rule.
"""

import math

from mhb.figlib import FULL, figure

M = 20000
C = 4 ** (2 / 3)


def f(t):
    return 1 - 2 * t


def g(t):
    return C * f(t) * abs(f(t))


MID = [(i + 0.5) / M for i in range(M)]
assert abs(sum(abs(f(t)) ** 3 for t in MID) / M - 0.25) < 1e-6
assert abs(sum(abs(g(t)) ** 1.5 for t in MID) / M - 1) < 1e-6
assert abs(sum(f(t) * g(t) for t in MID) / M - 4 ** (-1 / 3)) < 1e-6
assert abs(sum(abs(f(t)) for t in MID) / M - 0.5) < 1e-9
assert abs(4 ** (-1 / 3) - 0.630) < 5e-4

T = [i / 200 for i in range(201)]

ALT = ("Two panels over the interval from 0 to 1. Left: the line f falling from 1 to -1, the curve g falling from "
       "about 2.5 to about -2.5 and flat at the middle, and the sign of f, dashed, at 1 on the left half and -1 on "
       "the right half. Right: the product f g, which is a cubic curve from about 2.5 down to 0 at the middle and "
       "back up, and the V shape of the absolute value of f, from 1 to 0 and back to 1.")


@figure("n7-refl-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(0, 1.05, -2.7, 2.7, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-2, -1, 1, 2], over=0.08)
    left.path([(t, f(t)) for t in T], color="series1", width=0.9)
    left.path([(t, g(t)) for t in T], color="series2", width=0.9)
    left.path([(0, 1), (0.5, 1)], color="muted", width=0.8, dash="dashed")
    left.path([(0.5, -1), (1, -1)], color="muted", width=0.8, dash="dashed")
    left.label((0.12, f(0.12)), "f", pos="below left", size="scriptsize")
    left.label((0.1, g(0.1)), "g", pos="above right", size="scriptsize")
    left.label((0.3, 1), r"\operatorname{sgn} f", pos="above", size="scriptsize", color="muted")
    left.caption = "$f$, $g$ and $\\operatorname{sgn} f$"
    right.axes(0, 1.05, 0, 2.7, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1, 2], over=0.08)
    right.path([(t, f(t) * g(t)) for t in T], color="series2", width=0.9)
    right.path([(t, abs(f(t))) for t in T], color="muted", width=0.8, dash="dashed")
    right.label((0.12, f(0.12) * g(0.12)), "f g", pos="right", size="scriptsize")
    right.label((0.85, abs(f(0.85))), "|f|", pos="above left", size="scriptsize", color="muted")
    right.caption = "$f g$ and $|f|$"
