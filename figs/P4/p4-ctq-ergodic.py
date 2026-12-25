"""P4, Chapter 6, fig:ctq-ergodic. Fractions of time of the help desk.

One path of the birth and death chain with the birth rate 2/3 and the death rates min(k, 3)/3 per minute, from 0 callers,
up to 30000 minutes, from numpy seed 1. The program draws the fractions of time in 0, 1, 3 and 4 up to T on a log scale.
It checks that at the end each is within 0.02 of the stationary probabilities 1/9, 2/9, 4/27 and 8/81.
"""

import math
from fractions import Fraction as Fr

import numpy as np

from _ctq import birth_death, queue_law
from mhb.figlib import FULL, figure

END, SHOW = 30000.0, (0, 1, 3, 4)
T, X = birth_death(np.random.default_rng(1), lambda k: 2 / 3, lambda k: min(k, 3) / 3, 0, END)
PI = {0: Fr(1, 9), 1: Fr(2, 9), 3: Fr(4, 27), 4: Fr(8, 81)}
LAW = queue_law(2, 3, 5)
assert all(abs(float(PI[k]) - LAW[k]) < 1e-12 for k in SHOW)
GRID = np.logspace(1, math.log10(END), 220)
FRAC = {}
ts, xs = np.array(T + [END]), np.array(X)
for k in SHOW:
    spent = np.concatenate([[0.0], np.cumsum(np.diff(ts) * (xs == k))])
    FRAC[k] = [float(np.interp(g, ts, spent)) / g for g in GRID]
assert all(abs(FRAC[k][-1] - float(PI[k])) < 0.02 for k in SHOW)

if __name__ == "__main__":
    print(", ".join(f"{k}: {FRAC[k][-1]:.4f} (pi {float(PI[k]):.4f})" for k in SHOW))

ALT = ("Four wiggly curves against T from 10 to 30000 minutes on a log scale. They move strongly up to about 1000 "
       "minutes and then settle at four dashed levels: 2/9 for one caller, 4/27 for three, 1/9 for none and 8/81 for "
       "four.")


@figure("p4-ctq-ergodic", size=(FULL, 2.4), aspect="auto", alt=ALT)
def ergodic(c):
    x1 = math.log10(END)
    top = 0.1 * math.ceil(10 * max(max(v) for v in FRAC.values()))
    up = 5  # the height of the fraction 1 on the canvas
    c.axes(1, x1, 0, up * top, xlabel="T", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["10", "10^2", "10^3", "10^4"],
           yticks=[0, up * 0.1, up * 0.2, up * 0.3, up * 0.4],
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4"], over=0.12, origin=(1, 0))
    for k, col in zip(SHOW, ("series1", "series2", "series3", "series4")):
        p = float(PI[k])
        c.path([(1, up * p), (x1, up * p)], color=col, width=0.5, dash="dashed")
        c.curve([(math.log10(g), up * v) for g, v in zip(GRID, FRAC[k])], color=col, width=0.8)
        c.label((x1 + 0.02, up * (p + {0: 0.012, 4: -0.012}.get(k, 0))), str(k), pos="right", color=col, size="footnotesize")
