"""P4, Chapter 13, fig:dnsk-modulus. The median modulus of continuity of simulated rescaled walks.

Seed 5, 400 walks with 100 steps and 400 walks with 1600 steps, all +1 or -1. For d = j/n the modulus of the polygon
is the largest range of j + 1 neighbouring values at the grid times.
"""

import math

import numpy as np
from _dnsk import coin, rescaled

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)


def modulus(w, j):
    """The modulus of each row at the distance j of the grid."""
    s = np.lib.stride_tricks.sliding_window_view(w, j + 1, axis=1)
    return (s.max(axis=2) - s.min(axis=2)).max(axis=1)


SMALL, LARGE = (rescaled(coin(rng, (400, n))) for n in (100, 1600))
A = [(2 ** i / 100, float(np.median(modulus(SMALL, 2 ** i)))) for i in range(7)]
B = [(2 ** i / 1600, float(np.median(modulus(LARGE, 2 ** i)))) for i in range(11)]
SHARED = dict(B)
for d, m in A:
    if d >= 0.08:
        assert abs(m / SHARED[d] - 1) < 0.15
assert abs(A[0][1] - 0.1) < 1e-9 and abs(B[0][1] - 1 / 40) < 1e-9

ALT = ("Three rising lines of points on logarithmic scales. The lines for 100 and for 1600 steps nearly agree at "
       "the right end. The line for 1600 steps goes on to smaller distances and falls below 0.03. The third line has the "
       "same form as the second one and is higher.")


@figure("p4-dnsk-modulus", size=(0.72 * FULL, 2.3), aspect="auto", alt=ALT)
def draw(c):
    lg = math.log10
    c.axes(-3.35, 0, -1.8, 1.15, xlabel=r"\delta", ylabel=r"\omega_x(\delta)", xticks=[-3, -2, -1], yticks=[-1, 0, 1],
           xticklabels=["10^{-3}", "10^{-2}", "10^{-1}"], yticklabels=["0.1", "1", "10"], over=0.1, zero="", origin=(-3.35, -1.8))
    third = [(d, 4 * m) for d, m in B]
    for pts, col, dash in ((third, "series3", "dotted"), (B, "series2", "solid"), (A, "series1", "dashed")):
        q = [(lg(d), lg(m)) for d, m in pts]
        c.curve(q, color=col, width=0.9, dash=dash)
        for p in q:
            c.point(p, color=col, r=1.5)
    c.label((lg(B[6][0]), lg(4 * B[6][1])), r"\text{1600 steps, divided by 10}", pos="above left", size="footnotesize",
            color="series3")
    c.label((lg(B[1][0]), lg(B[1][1])), "n = 1600", pos="below right", size="footnotesize", color="series2")
    c.label((lg(A[0][0]), lg(A[0][1])), "n = 100", pos="below right", size="footnotesize", color="series1")
