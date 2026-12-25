"""P4, Chapter 7, fig:renw-function. The renewal function U(t) = t/2 - 1/4 + exp(-2t)/4 of the lamp.

The gaps are gamma with shape 2 and rate 1. The dots are means of N_t over 20000 lamps from numpy seed 3, and the
program checks that each is within 0.03 of U(t).
"""

import math

import numpy as np
from _renw import lamps

from mhb.figlib import FULL, figure

T, RUNS = 6, 20000


def u(t):
    return t / 2 - 0.25 + math.exp(-2 * t) / 4


S = lamps(np.random.default_rng(3), RUNS, T)
DOTS = [(t, float((S <= t).sum() / RUNS)) for t in (0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6)]
assert all(abs(y - u(t)) < 0.03 for t, y in DOTS)

ALT = ("Panel a shows a curve that starts flat at 0 and becomes parallel to the dashed line t over 2, a little below "
       "it, with twelve dots on the curve. Panel b shows the difference, which falls from 0 and is close to the dashed "
       "level minus one quarter from the time 2 on.")
GRID = [T * i / 150 for i in range(151)]


@figure("p4-renw-function", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def function(a, b):
    a.axes(0, T, 0, 3, xlabel="t", ylabel="", xticks=[2, 4, 6], yticks=[1, 2, 3], over=0.15)
    a.path([(0, 0), (T, 3)], color="muted", width=0.7, dash="dashed")
    a.curve([(t, u(t)) for t in GRID], color="series1", width=1.0)
    for p in DOTS:
        a.point(p, color="series1", r=1.4)
    a.label((3.4, 1.7), r"t / \mu", pos="above left", size="footnotesize", gap=3)
    a.label((4.5, u(4.5)), "U(t)", pos="below right", size="footnotesize", color="series1", gap=3)
    a.caption = "the renewal function"
    b.axes(0, T, -0.3, 0, xlabel="t", ylabel="", xticks=[2, 4], yticks=[-0.25], yticklabels=[r"-\frac14"],
           over=0.02, zero="0")
    b.path([(0, -0.25), (T, -0.25)], color="muted", width=0.7, dash="dashed")
    b.curve([(t, u(t) - t / 2) for t in GRID], color="series1", width=1.0)
    b.label((0.8, u(0.8) - 0.4), r"U(t) - t / \mu", pos="above right", size="footnotesize", color="series1", gap=3)
    b.caption = r"the distance from the line"
