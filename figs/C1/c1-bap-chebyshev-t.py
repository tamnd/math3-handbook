"""C1, Chapter 4, fig:bap-chebyshev-t. The Chebyshev polynomials T_1, ..., T_5 on [-1, 1].

They are computed by the recurrence T_(k+1) = 2x T_k - T_(k-1), as in the Go package, and the program checks
T_k(cos t) = cos(kt) on a grid. For T_5 it marks the 5 zeros cos((2j - 1) pi/10) and the 6 extreme points
cos(j pi/5), where T_5 takes the values +-1 with alternating signs.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

T = np.linspace(-1, 1, 2001)
P = [np.ones_like(T), T.copy()]
for k in range(1, 5):
    P.append(2 * T * P[k] - P[k - 1])
TH = np.arccos(T)
assert all(np.allclose(P[k], np.cos(k * TH), atol=1e-12) for k in range(6))
ZEROS = np.cos((2 * np.arange(1, 6) - 1) * np.pi / 10)
EXT = np.cos(np.arange(6) * np.pi / 5)
assert np.allclose(np.cos(5 * np.arccos(ZEROS)), 0, atol=1e-12)
assert np.allclose(np.cos(5 * np.arccos(EXT)), [(-1) ** j for j in range(6)])

ALT = ("A plot over x from -1 to 1 of the Chebyshev polynomials T_1 to T_5. Each one stays between -1 and 1. T_1 is "
       "the diagonal and T_k swings k times from one of the lines y = 1, y = -1 to the other. T_5 is drawn in the "
       "accent colour, with its five zeros as hollow circles and its six extreme points, at both ends and at four "
       "points inside, as dots on the lines y = 1 and y = -1.")


@figure("c1-bap-chebyshev-t", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def chebyshev_t(c):
    c.axes(-1, 1, -1.1, 1.1, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-1, 0, 1],
           origin=(-1, -1.1), zero="", over=0.06, grid=True)
    for k in range(1, 5):
        c.curve([(float(t), float(p)) for t, p in zip(T[::10], P[k][::10])], color="muted", width=style.VECTOR)
    c.curve([(float(t), float(p)) for t, p in zip(T[::5], P[5][::5])], color="accent", width=style.CURVE)
    for z in ZEROS:
        c.point((float(z), 0.0), r=1.5, hollow=True, color="accent")
    for j, x in enumerate(EXT):
        c.point((float(x), float((-1) ** j)), r=1.5)
    c.label((1, 1), r"T_5", pos="right", size="footnotesize", color="accent")
