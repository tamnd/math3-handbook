"""C3, Chapter 13, fig:pcd-saddle-minres. MINRES from x_0 = 0 on the saddle point system K x = b of
fig:pcd-saddle with b = (1, ..., 1), and on the split preconditioned system C^-1 K C^-T y = C^-1 b with P = C C^T,
as in the Go test TestSaddle. The program checks that the first reaches a relative residual of 1e-8 at step 26, and
that the second has the residuals 1, 0.6039, 0.4611 and then below 1e-14, so it ends at step 3."""

import math

import numpy as np

from _arn import ylog_axes
from _gmr import first_below, minres
from _pcd import saddle
from mhb.figlib import WIDE, figure

K, P = saddle(20, 8)
C = np.linalg.cholesky(P)
Ci = np.linalg.inv(C)
H = Ci @ K @ Ci.T
B = np.ones(28)
H1 = minres(lambda x: K @ x, B, 200, 1e-10)[0]
H2 = minres(lambda x: H @ x, Ci @ B, 200, 1e-10)[0]
H1, H2 = H1 / H1[0], H2 / H2[0]
assert first_below(H1, 1e-8) == 26
assert len(H2) == 4 and [round(v, 4) for v in H2[:3]] == [1.0, 0.6039, 0.4611] and H2[3] < 1e-14

ALT = ("A plot on a log scale of the MINRES residual against the step k from 0 to 28. Without a preconditioner "
       "the curve falls slowly and reaches 10^{-8} at step 26. With the block preconditioner it ends at step 3.")


@figure("c3-pcd-saddle-minres", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def saddle_minres(c):
    ylog_axes(c, 0, 29, -10, 0.3, "k", "", [0, 4, 8, 12, 16, 20, 24, 28], [-10, -8, -6, -4, -2, 0], over=0.3)
    c.polyline([(k, math.log10(v)) for k, v in enumerate(H1) if v > 1e-10], color="ink", width=1.0)
    c.polyline([(k, math.log10(max(v, 1e-10))) for k, v in enumerate(H2)], color="accent", width=1.0)
    c.label((14, math.log10(H1[14])), "K", pos="above right", size="footnotesize")
    c.label((3.2, -5), r"C^{-1} K C^{-\mathsf T}", pos="right", size="footnotesize", color="accent")
