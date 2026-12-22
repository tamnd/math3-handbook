"""T3, Chapter 7, fig:anxf-waves. The first three waves divided by sqrt(x), and minus their sum with (psi(x) - x)/sqrt(x).

The program checks the amplitudes 0.1414, 0.0951 and 0.0799."""

from math import exp, log, sqrt

import numpy as np

from _anxf import heights, jumps, wave
from mhb.figlib import FULL, figure

G = heights(100)[:3]
assert all(abs(2 / abs(0.5 + 1j * g) - a) < 5e-5 for g, a in zip(G, (0.1414, 0.0951, 0.0799)))
A, B = 3.0, 6.0
U = np.linspace(A, B, 1200)
W = [wave(np.exp(U), g) / np.exp(U / 2) for g in G]
D = [(log(x), y) for x, y in jumps(exp(A), exp(B), lambda psi, x: (psi - x) / sqrt(x))]
LOW, TOP = min(y for _, y in D), max(y for _, y in D)
assert -0.95 < LOW and TOP < 0.72
UP = 1.0                                            # the height of the axis of the upper part
ALT = ("Two parts over log x from 3 to 6. The upper part has three waves around one axis, with the amplitudes 0.14, 0.10 and "
       "0.08 and about 7, 10 and 12 periods. In the lower part a thick smooth curve, minus the sum of the waves, goes up and "
       "down together with a thin ragged line that has jumps.")


@figure("t3-anxf-waves", size=(FULL, 3.4), aspect="auto", alt=ALT)
def waves(c):
    c.axes(A, B, -1, 1.25, xlabel=r"\log x", ylabel="", xticks=[3, 4, 5, 6], yticks=(), origin=(A, -1), over=0.06, zero="")
    for y0, marks in ((UP, (-0.1, 0, 0.1)), (0, (-0.5, 0, 0.5))):
        c.construction((A, y0), (B, y0))
        for m in marks:
            c.tick((A, y0 + m), (1, 0))
            c.label((A, y0 + m), f"{m:g}", pos="left", size="footnotesize", gap=4)
    for w, color, dash in zip(W, ("series1", "series2", "series3"), ("solid", "dashed", "dotted")):
        c.curve(list(zip(U, UP + w)), color=color, dash=dash, width=1.0)
    c.curve(D, color="ink", width=0.6)
    c.curve(list(zip(U, -sum(W))), color="series1", width=1.6)
