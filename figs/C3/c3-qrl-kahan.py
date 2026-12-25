"""C3, Chapter 4, fig:qrl-kahan. The diagonal of R from QR with column pivoting of the Kahan matrix K_50(1.2),
against its singular values.

The program builds the matrix as Kahan(50, 1.2, 25) of examples/C3/qr does, runs Householder QR with column
pivoting (_qrl.column_pivoting) and computes the singular values with numpy. It checks that column pivoting makes
no exchange, that |r_ii| = s^(i-1) to a relative 10^-10, the values sigma_50 = 1.556e-8, |r_50,50| = 3.179e-2 and
sigma_49 = 3.98e-2 that TestKahan prints, and the claim of the caption: sigma_i / |r_ii| lies between 1 and 10 for
i < 50, and sigma_50 / |r_50,50| is below 10^-6."""

import math

import numpy as np

from _c3 import logaxes
from _qrl import column_pivoting, kahan
from mhb.figlib import WIDE, figure

N, THETA = 50, 1.2
S = math.sin(THETA)
K = kahan(N, THETA, 25)
R, P = column_pivoting(K)
assert P == list(range(N))
D = np.abs(np.diag(R))
for i in range(N):
    assert abs(D[i] / S ** i - 1) < 1e-10
SV = np.linalg.svd(K, compute_uv=False)
assert abs(SV[-1] - 1.556e-8) < 1e-11 and abs(D[-1] - 3.179e-2) < 1e-5 and abs(SV[-2] - 3.98e-2) < 1e-4
RATIO = SV[:-1] / D[:-1]
assert RATIO.min() > 1 and RATIO.max() < 10
assert SV[-1] / D[-1] < 1e-6

ALT = ("A plot against the index i from 1 to 50 of two sequences on a scale of powers of ten from 10 to the -9 to "
       "10. The black dots |r_ii| = s to the i - 1 fall on a straight line from 1 at i = 1 to about 3 times 10 to "
       "the -2 at i = 50. The accent dots sigma_i lie on or a little above the black ones after the first, which is "
       "6.1, down to 4 times 10 to the -2 at i = 49, and the last one drops to 1.6 times 10 to the -8.")


@figure("c3-qrl-kahan", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def kahan_fig(c):
    logaxes(c, 0, 51, -9, 1.2, xlabel="i", ylabel="", xticks=[1, 10, 20, 30, 40, 50], xlog=False,
            yticks=[-8, -6, -4, -2, 0])
    for i in range(N):
        c.point((i + 1, math.log10(SV[i])), r=1.4, color="accent")
        c.point((i + 1, math.log10(D[i])), r=1.1, color="ink")
    c.label((50, math.log10(SV[-1])), r"\sigma_{50}", pos="left", size="footnotesize", color="accent", gap=4)
    c.label((50, math.log10(D[-1])), r"\lvert r_{50, 50} \rvert", pos="below", size="footnotesize", gap=4)
    c.label((8, math.log10(SV[7])), r"\sigma_i", pos="above", size="footnotesize", color="accent", gap=4)
    c.label((20, math.log10(D[19])), r"\lvert r_{ii} \rvert", pos="below left", size="footnotesize", gap=4)
