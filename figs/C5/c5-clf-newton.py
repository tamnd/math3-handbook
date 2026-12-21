"""C5, Chapter 5, fig:clf-newton. The error l(beta_hat) - l after s steps against s + 1, both on log scales, for the
logistic model on the 10 mean measurements of the 400 standardized training tumours. IRLS (dots) starts at
l(0) = -400 log 2 = -277.26, an error of 223, and is below 10^-9 after 8 steps; it stops after 10 steps at
l = -54.0822. Gradient ascent with the step 4 / M, M the largest eigenvalue of D^T D, is 23.0 away after 10 steps,
5.81 after 100 and still 0.090 after 100000. The program checks these numbers."""

import numpy as np

from _clf import ascent, irls, tumours
from mhb.figlib import WIDE, figure

Xtr, ytr, _, _, _ = tumours()
_, LS, GS = irls(Xtr, ytr)
TOP = LS[-1]
assert len(LS) == 11 and round(TOP, 4) == -54.0822 and round(LS[0], 2) == -277.26
GAP = TOP - LS
assert round(GAP[0]) == 223 and GAP[7] > 1e-9 > GAP[8] > 1e-10
assert np.allclose(GS[6:10], [0.414, 2.13e-2, 6.27e-5, 5.17e-10], rtol=0.005)
STEPS = 100000
A = TOP - ascent(Xtr, ytr, STEPS)
assert (round(A[10], 1), round(A[100], 2), round(A[STEPS], 3)) == (23.0, 5.81, 0.090)
assert np.all(np.diff(A) <= 1e-12)
KEEP = np.unique(np.round(np.logspace(0, np.log10(STEPS + 1), 200)).astype(int)) - 1
IRLS = [(np.log10(s + 1), np.log10(GAP[s])) for s in range(9)]
ASC = [(np.log10(s + 1), np.log10(A[s])) for s in KEEP]

ALT = ("A plot on log scales of the error against the number of steps plus one, from 1 to 100001. The dots of IRLS "
       "fall slowly at first and then plunge: 223 at the start, then below 10 to the -9 after 8 steps. The line of "
       "gradient ascent starts at the same point and falls slowly, to 23 after 10 steps, 5.81 after 100 and 0.090 "
       "after 100000.")


@figure("c5-clf-newton", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def newton(c):
    c.axes(0, 5.2, -10, 3, xlabel="s + 1", ylabel="", xticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"], yticks=[-10, -8, -6, -4, -2, 0, 2],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1", "10^2"], origin=(0, -10),
           over=0.3, zero="")
    c.text((0, 3.6), "error", pos="right", size="footnotesize")
    c.curve(ASC, color="series2")
    c.path(IRLS, color="series1", width=0.6)
    c.points(IRLS, color="series1", r=1.6)
    c.text((3.4, 1.6), "gradient ascent", color="series2", size="footnotesize", halo=True)
    c.text((1.3, -6.5), "IRLS", color="series1", size="footnotesize", halo=True)
