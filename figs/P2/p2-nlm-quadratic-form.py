"""P2, Chapter 12, fig:nlm-quadratic-form (05-nlm-quadratic-forms.md). When is a quadratic form chi-squared?

The method: numpy seed 5. First a 6 x 3 standard normal matrix, whose QR factor Q gives the projection A = Q Q^T onto
a random subspace of dimension 3; then 20000 standard normal vectors Z in R^6. Panel (a) is the histogram of
Z^T A Z, panel (b) of 2 Z_1^2 + 0.5 Z_2^2 + 0.5 Z_3^2, both with the bin width 0.5 and the chi^2(3) density. The
program checks that A is a projection of trace 3, the means 3, the variances 6 and 9 to within 7 percent, and that
the histogram of (a) is within 0.012 of the density in every bin.
"""

import numpy as np
from nlmkit import chi2_pdf, steps

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(5)
Q, _ = np.linalg.qr(RNG.standard_normal((6, 3)))
A = Q @ Q.T
assert np.allclose(A @ A, A) and abs(np.trace(A) - 3) < 1e-12
Z = RNG.standard_normal((20000, 6))
QA = ((Z @ Q) ** 2).sum(1)
QB = 2 * Z[:, 0] ** 2 + 0.5 * Z[:, 1] ** 2 + 0.5 * Z[:, 2] ** 2
assert abs(QA.mean() - 3) < 0.1 and abs(QB.mean() - 3) < 0.1
assert abs(QA.var() / 6 - 1) < 0.07 and abs(QB.var() / 9 - 1) < 0.07
EDGES = np.arange(0, 16.001, 0.5)
HA = np.histogram(QA, bins=EDGES)[0] / (20000 * 0.5)
HB = np.histogram(QB, bins=EDGES)[0] / (20000 * 0.5)
MIDS = (EDGES[:-1] + EDGES[1:]) / 2
EXACT = np.array([(chi2_pdf(a, 3) + 4 * chi2_pdf(m, 3) + chi2_pdf(b, 3)) / 6
                  for a, m, b in zip(EDGES[:-1], MIDS, EDGES[1:])])
assert np.abs(HA - EXACT).max() < 0.012
ALT = ("Two histograms with the same smooth chi-squared density with 3 degrees of freedom drawn over them. In the left "
       "panel the bars follow the curve. In the right panel the bars are higher near 0 and have a longer tail to the "
       "right than the curve.")


def panel(c, h, title):
    c.axes(0, 16, 0, 0.32, xlabel="q", ylabel="", xticks=[0, 4, 8, 12, 16], yticks=[0.1, 0.2, 0.3],
           origin=(0, 0), zero="", over=0.02)
    c.region(steps(EDGES, np.minimum(h, 0.32)), color="series1", edge="series1", width=style.CONSTR)
    c.function(lambda x: chi2_pdf(x, 3), 0.001, 16, n=300, color="series2", width=style.CURVE)
    c.caption = title


@figure("p2-nlm-quadratic-form", size=(FULL, 2.0), panels=2, aspect="auto", alt=ALT)
def qf(a, b):
    panel(a, HA, "a projection of rank 3")
    panel(b, HB, r"$\operatorname{diag}(2, 0.5, 0.5, 0, 0, 0)$")
