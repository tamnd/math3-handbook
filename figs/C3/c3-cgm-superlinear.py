"""C3, Chapter 12, fig:cgm-superlinear. CG in floating point on a diagonal matrix of order 400 with the eigenvalues 1, 2,
4 and 397 points equally spaced in [10, 1000], with b = (1, ..., 1)/20. The program finds the first step at which the
three smallest eigenvalues of J_k, the Lanczos matrix built from the CG coefficients, are within 1 percent of 1, 2
and 4, and checks that it is step 68. It checks that the energy norm of the error falls between steps 10 and 50 at
an average rate within 15 percent of sigma for kappa = 1000, that between steps 70 and 110 it falls faster than
sigma for kappa = 100, and that it falls below 1e-10 at step 133, against 375 steps for the bound 2 sigma^k with
kappa = 1000."""

import math

import numpy as np

from _arn import ylog_axes
from _cgm import cg, first_below, lanczos_from_cg, sigma
from mhb.figlib import WIDE, figure

D = np.r_[1.0, 2.0, 4.0, np.linspace(10, 1000, 397)]
B = np.full(400, 0.05)
ERR, ALPHA, RR = cg(lambda x: D * x, B, 140, B / D)
H = ERR / ERR[0]


def caught(k):
    th = np.linalg.eigvalsh(lanczos_from_cg(ALPHA[:k], RR))
    return all(abs(th[i] - D[i]) < 0.01 * D[i] for i in range(3))


KC = next(k for k in range(3, 140) if caught(k))
assert KC == 68


def slope(i, j):
    return math.log10(H[j] / H[i]) / (j - i)


S1, S2 = math.log10(sigma(1000)), math.log10(sigma(100))
assert abs(slope(10, 50) / S1 - 1) < 0.15 and slope(70, 110) < S2
assert first_below(H, 1e-10) == 133 and math.ceil(math.log(2e10) / math.log(1 / sigma(1000))) == 375

ALT = ("A plot on a log scale of the energy norm of the error of CG against the step k from 0 to 140. Up to step "
       "60 the curve follows a dashed line of the rate for kappa = 1000. A mark at step 68 shows where the three "
       "smallest Ritz values are within 1 percent of the eigenvalues 1, 2 and 4. After it the curve bends down "
       "and falls at least as fast as a second dashed line of the rate for kappa = 100, reaching 10^{-10} at "
       "step 133.")


@figure("c3-cgm-superlinear", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def superlinear(c):
    ylog_axes(c, 0, 141, -10, 0.3, "k", "", [0, 20, 40, 60, 80, 100, 120, 140], [-10, -8, -6, -4, -2, 0],
              over=0.3)
    c.polyline([(k, math.log10(v)) for k, v in enumerate(H) if v > 1e-10], color="accent", width=1.1)
    c.polyline([(k, S1 * k) for k in (0, 140)], color="muted", width=0.6, dash="dashed")
    y = math.log10(H[KC])
    c.polyline([(KC, y), (140, y + S2 * (140 - KC))], color="muted", width=0.6, dash="dashed")
    c.segment((KC, y - 0.9), (KC, y + 0.9), color="ink", width=0.8)
    c.label((KC, y + 0.9), "k = 68", pos="above", size="footnotesize")
