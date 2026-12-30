"""C13, Chapter 3, fig:vred-antithetic. The graph of e^x on [0, 1] with five antithetic pairs: for u from numpy's
generator with the seed 3400, the points (u, e^u) and (1 - u, e^(1 - u)) on the graph, the chord between them, and
its midpoint (1/2, (e^u + e^(1 - u))/2). Checked: every midpoint lies within 0.21 of e - 1, while the five values
e^u spread over more than 0.9."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

THETA = math.e - 1
U = np.random.default_rng(3400).random(5)
MID = (np.exp(U) + np.exp(1 - U)) / 2
VALS = np.r_[np.exp(U), np.exp(1 - U)]
assert np.all(np.abs(MID - THETA) <= 0.21)
assert np.exp(U).max() - np.exp(U).min() > 0.9

ALT = ("The increasing curve y = e^x for x from 0 to 1. Five pairs of points sit on the curve at u and 1 - u, "
       "joined by thin chords. The midpoints of the chords all lie on the vertical line x = 1/2, in a short stretch "
       "around the dashed horizontal line at height e - 1.")


@figure("c13-vred-antithetic", size=(3.2, 2.8), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 1.05, 0.8, 2.85, xlabel="x", ylabel="y", xticks=[0, 0.5, 1], yticks=[1, 1.5, 2, 2.5],
           origin=(0, 0.8), over=0.1)
    xs = np.linspace(0, 1, 120)
    c.curve(np.c_[xs, np.exp(xs)], color="ink")
    c.segment((0, THETA), (1, THETA), color="muted", width=style.CTRL, dash="dashed")
    c.label((1, THETA), r"e - 1", pos="right", size="footnotesize")
    for u, m in zip(U, MID):
        p, q = (u, math.exp(u)), (1 - u, math.exp(1 - u))
        c.segment(p, q, color="muted", width=style.CTRL)
        c.point(p, color="series1", r=1.5)
        c.point(q, color="series2", r=1.5)
        c.point((0.5, m), color="series3", r=1.5)
