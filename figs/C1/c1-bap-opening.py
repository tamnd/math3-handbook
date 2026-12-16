"""C1, Chapter 4, fig:bap-opening. The error of the best approximation of e^x of degree 4 on [-1, 1].

The program runs the Remez algorithm (the helper _bap.remez, as in the Go package examples/C1/approx) and checks
that E_4 = 5.4667e-4, the value of the Go example, and that the error takes the values +-E_4 with alternating signs
at 6 points, the two ends among them. The error is drawn in units of 10^-4.
"""

import numpy as np

from _bap import clenshaw, remez
from mhb.figlib import FULL, figure, style

C, E, MX, REF = remez(np.exp, 4, rel=1e-12)
T = np.linspace(-1, 1, 1601)
ERR = np.exp(T) - clenshaw(C, T)
assert abs(MX - 5.4667e-4) < 1e-8 and abs(np.abs(ERR).max() - MX) < 1e-9
EV = np.exp(REF) - clenshaw(C, REF)
assert len(REF) == 6 and abs(REF[0] + 1) < 1e-9 and abs(REF[-1] - 1) < 1e-9
assert np.allclose(np.abs(EV), MX, rtol=1e-6) and all(EV[i] * EV[i + 1] < 0 for i in range(5))
S = 1e4

ALT = ("A plot over x from -1 to 1 of a wavy error curve between two dashed horizontal lines at plus and minus 5.47 "
       "times 10^-4. The curve touches the lines six times, alternately the upper and the lower one, at both ends "
       "and at four points inside; these six points are marked with dots.")


@figure("c1-bap-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-1, 1, -7, 7, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-5, 0, 5],
           yticklabels=["-5", "0", "5"], origin=(-1, -7), zero="", over=0.06, grid=True)
    for y in (MX * S, -MX * S):
        c.segment((-1, y), (1, y), color="muted", width=style.CONSTR, dash="dashed")
    c.curve([(float(t), float(e * S)) for t, e in zip(T[::4], ERR[::4])], color="accent", width=style.CURVE)
    for x, e in zip(REF, EV):
        c.point((float(x), float(e * S)), r=1.6)
    c.label((1, MX * S), r"E_4", pos="right", size="footnotesize")
    c.label((1, -MX * S), r"-E_4", pos="right", size="footnotesize")
    c.label((-1, 7), r"\times 10^{-4}", pos="right", size="footnotesize", gap=4)
