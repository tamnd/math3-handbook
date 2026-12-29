"""C17, Chapter 11, fig:scbr-newton. The decrement of Newton's method for the polygon of the volume.

The program runs the method of Section 11.3 from x_0 = (1, 1) on the barrier of the polygon of the volume, and checks
the values of the table of ex:scbr-volume-centre. It draws log10 lambda(x_k) for k = 0, ..., 5, and for each full
step the bound (lambda_k / (1 - lambda_k))^2 of Theorem 11.3 at k + 1, which the true value never exceeds.
"""

import math

from _scbr import VOLUME

from mhb.figlib import figure

RUN = VOLUME.newton((1, 1), 6)
LAM = [lam for _, lam in RUN]
TABLE = [0.563, 0.265, 5.86e-2, 3.47e-4, 4.58e-8]
for got, want in zip(LAM, TABLE):
    assert abs(got / want - 1) < 1e-2, (got, want)
assert LAM[5] < 1e-13
assert abs(VOLUME.phi(RUN[0][0]) + 3 * math.log(2)) < 1e-12
assert abs(VOLUME.phi(RUN[1][0]) + 2.2224) < 1e-4
BOUND = [(k + 1, (LAM[k] / (1 - LAM[k])) ** 2) for k in range(2, 5)]
for k, b in BOUND:
    assert LAM[k] <= b
LOG = [(k, math.log10(max(lam, 1e-16))) for k, lam in enumerate(LAM)]

ALT = ("A plot with k from 0 to 5 across and log10 of lambda up, from -16 to 0. Six filled dots joined by a line "
       "mark the decrement: near 0 at k = 0 and 1, then -1.2, -3.5, -7.3 and -15. The line bends down more and more "
       "steeply. Three hollow dots at k = 3, 4 and 5 mark the bounds of the full steps, each a little above the "
       "filled dot.")


@figure("c17-scbr-newton", size=(3.3, 2.3), aspect="auto", alt=ALT)
def newton(a):
    a.view(-0.9, 6.0, -17.0, 2.2)
    a.axes(0, 5.3, -16, 0.8, xlabel="k", ylabel=r"\log_{10} \lambda", xticks=(0, 1, 2, 3, 4, 5),
           yticks=(-15, -10, -5, 0), origin=(0, -16), over=0.3)
    a.curve(LOG, color="accent")
    for p in LOG:
        a.point(p, color="accent")
    for k, b in BOUND:
        a.point((k, math.log10(b)), color="ink", hollow=True)
    a.label((3, math.log10(BOUND[0][1])), r"\big(\tfrac{\lambda}{1 - \lambda}\big)^2", pos="right", gap=5,
            size="small", halo=True)
