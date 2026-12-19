"""C3, Chapter 12, fig:cgm-finite. CG on the diagonal matrix of order 48 with the eigenvalues of Strakos,
lambda_i = 0.1 + (i - 1)/47 (100 - 0.1) 0.875^(48 - i), and b = (1, ..., 1)/sqrt(48), in floating point with no
reorthogonalization and with full reorthogonalization of the residuals. The program checks that the energy norm of
the error falls below 1e-8 at step 47 with full reorthogonalization and at step 90 without it, and below 1e-4 at
step 40 and at step 60."""

import math

import numpy as np

from _arn import ylog_axes
from _cgm import cg, first_below, strakos
from mhb.figlib import WIDE, figure

D = strakos()
B = np.ones(48) / math.sqrt(48)
PLAIN = cg(lambda x: D * x, B, 110, B / D)[0]
FULL = cg(lambda x: D * x, B, 48, B / D, full=True)[0]
PLAIN, FULL = PLAIN / PLAIN[0], FULL / FULL[0]
assert (first_below(FULL, 1e-8), first_below(PLAIN, 1e-8)) == (47, 90)
assert (first_below(FULL, 1e-4), first_below(PLAIN, 1e-4)) == (40, 60)

ALT = ("A plot on a log scale of the energy norm of the error of CG against the step k from 0 to 110 for a "
       "matrix of order 48. With full reorthogonalization the curve falls below 10^{-8} at step 47. In plain "
       "floating point the curve follows it at first, then lags behind with flat stretches, and reaches "
       "10^{-8} only at step 90.")


@figure("c3-cgm-finite", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def finite(c):
    ylog_axes(c, 0, 111, -14, 0.3, "k", "", [0, 20, 40, 48, 60, 80, 100], [-14, -12, -8, -4, 0], over=0.3)
    c.polyline([(k, math.log10(v)) for k, v in enumerate(PLAIN) if v > 1e-14], color="accent", width=1.1)
    c.polyline([(k, math.log10(v)) for k, v in enumerate(FULL) if v > 1e-14], color="ink", width=1.0,
               dash="dashed")
    c.label((70, math.log10(PLAIN[70])), "no reorthogonalization", pos="above right", size="footnotesize",
            color="accent", math=False)
    c.label((44, math.log10(FULL[44])), "full", pos="left", size="footnotesize", math=False)
