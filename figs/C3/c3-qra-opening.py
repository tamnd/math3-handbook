"""C3, Chapter 7, fig:qra-opening. The QR iteration A <- R Q + mu I on the discrete Laplacian of order 6 (2 on the
diagonal, -1 beside it), with three shift rules: no shift, the Rayleigh shift mu = a_66 and the Wilkinson shift.
The plot shows |a_65| after each of 12 steps.

The program checks the numbers in the text: without a shift |a_65| falls by the factor lambda_1 / lambda_2 = 0.263
per step and reaches 1.1e-7 after 12 steps; the Rayleigh shift stays at 2, the centre of the spectrum, and |a_65|
stalls at 0.45; the Wilkinson shift gives 0.50, 2.6e-2, 3.7e-6 and 4.6e-17 in the first four steps."""

import math

import numpy as np

from _c3 import logaxes
from _qra import qr_iterate, rayleigh, wilkinson_of
from mhb.figlib import WIDE, figure

N, K = 6, 12
L = 2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
LAM = 2 - 2 * np.cos(np.arange(1, N + 1) * np.pi / (N + 1))
NONE, A0 = qr_iterate(L, lambda A: 0.0, K)
RAY, _ = qr_iterate(L, rayleigh, K)
WIL, _ = qr_iterate(L, wilkinson_of, K)
assert abs(LAM[0] / LAM[1] - 0.263) < 5e-4 and abs(A0[-1, -1] - LAM[0]) < 1e-6
assert all(0.25 < b / a < 0.28 for a, b in zip(NONE[4:], NONE[5:])) and 1.0e-7 < NONE[-1] < 1.2e-7
assert all(0.44 < r < 0.46 for r in RAY[2:])
assert 0.49 < WIL[0] < 0.51 and 2.5e-2 < WIL[1] < 2.7e-2 and 3.6e-6 < WIL[2] < 3.8e-6 and 4.5e-17 < WIL[3] < 4.7e-17
assert WIL[4] < 1e-48

ALT = ("A log plot of the size of the last subdiagonal entry against the step number from 1 to 12, from 1 down to "
       "10 to the -20. The grey line without a shift falls on a straight line to about 10 to the -7. The dashed "
       "line of the Rayleigh shift stays flat at 0.45. The accent line of the Wilkinson shift drops steeply, "
       "reaching 4.6 times 10 to the -17 at step 4.")


@figure("c3-qra-opening", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def opening(c):
    logaxes(c, 0, 12.5, -20, 0.5, xlabel=r"\text{step}", ylabel=r"\lvert a_{65} \rvert",
            xticks=[1, 4, 8, 12], yticks=[-20, -15, -10, -5, 0], xlog=False, xticklabels=["1", "4", "8", "12"])
    steps = range(1, K + 1)
    c.polyline([(k, math.log10(v)) for k, v in zip(steps, NONE)], color="muted", width=1.0)
    c.polyline([(k, math.log10(v)) for k, v in zip(steps, RAY)], color="ink", width=0.8, dash="dashed")
    pts = [(k, math.log10(v)) for k, v in zip(steps, WIL) if v > 1e-20]
    c.polyline(pts, color="accent", width=1.1)
    for p in pts:
        c.point(p, r=1.4, color="accent")
    c.label((12.3, math.log10(NONE[-1])), r"\text{no shift}", pos="above left", size="footnotesize", gap=2)
    c.label((12.3, math.log10(RAY[-1])), r"\text{Rayleigh}", pos="below left", size="footnotesize", gap=2)
    c.label(pts[-1], r"\text{Wilkinson}", pos="right", size="footnotesize", gap=3)
