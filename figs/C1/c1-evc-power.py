"""C1, Chapter 9, fig:evc-power. The power method on a symmetric 6 x 6 matrix A = Q diag(10, 8, 5, 3, 2, 1) Q^T,
with Q the orthogonal factor of a Gaussian matrix (numpy seed 3) and x_0 = (1, ..., 1). The program plots the angle
between x_k and the eigenvector v_1, and the error |R(x_k) - 10| of the Rayleigh quotient. It checks that over
steps 30 to 50 the angle falls by the factor 0.8 = lambda_2 / lambda_1 per step and the Rayleigh quotient error by
0.64 = 0.8^2, each to within 2 percent."""

import math

import numpy as np

from _c1 import logaxes
from _evc import angle, power
from mhb.figlib import WIDE, figure

LAM = np.array([10.0, 8, 5, 3, 2, 1])
Q, _ = np.linalg.qr(np.random.default_rng(3).standard_normal((6, 6)))
A = Q @ np.diag(LAM) @ Q.T
K = 60
XS, RQ = power(A, np.ones(6), K)
ANG = [angle(x, Q[:, 0]) for x in XS[:K]]
ERR = [abs(r - 10) for r in RQ]
rate_a = (ANG[50] / ANG[30]) ** (1 / 20)
rate_r = (ERR[50] / ERR[30]) ** (1 / 20)
assert abs(rate_a - 0.8) < 0.016 and abs(rate_r - 0.64) < 0.0128, (rate_a, rate_r)

ALT = ("A plot against the step k, 0 to 60, on a scale of powers of ten. The black curve is the angle between the "
       "power iterate and the top eigenvector; after a slow start it falls along a straight line of slope 0.8 per "
       "step to about 3 x 10^-5 at step 60. The accent curve is the error of the Rayleigh quotient; it falls twice as "
       "fast on the log scale, along slope 0.64 per step, to about 10^-9. Dashed lines show the two rates.")


@figure("c1-evc-power", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, K, -10, 1, xlabel="k", xticks=[0, 20, 40, 60], yticks=[-10, -8, -6, -4, -2, 0], xlog=False,
            xticklabels=["0", "20", "40", "60"], over=0.2)
    c.polyline([(k, math.log10(v)) for k, v in enumerate(ANG)], color="ink", width=1.0)
    c.polyline([(k, math.log10(v)) for k, v in enumerate(ERR) if v > 1e-13], color="accent", width=1.0)
    for data, rate in ((ANG, 0.8), (ERR, 0.64)):
        k0 = 30
        f = lambda k: math.log10(data[k0]) + (k - k0) * math.log10(rate) + 0.6
        c.segment((15, f(15)), (K, f(K)), color="muted", width=0.5, dash="dashed")
    k = 50
    c.label((k, math.log10(ANG[k])), "\\angle(x_k, v_1)", pos="below", size="footnotesize", gap=4)
    k = 26
    c.label((k, math.log10(ERR[k])), "|R(x_k) - \\lambda_1|", pos="below left", size="footnotesize",
            color="accent", gap=4)
