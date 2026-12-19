"""C3, Chapter 5, fig:svdc-picard. The Picard plot of the deblurring problem of Section 5.6 (_svdc.problem, the
mirror of svd.Problem): the singular values sigma_i of the blurring matrix, the coefficients |u_i^T b| of the noisy
right side, and their ratios, the sizes of the coefficients of the naive solution.

The program checks the numbers in the text: the noise e has norm 3.98e-3, so its coefficients have the typical size
||e|| / 8 = 5.0e-4; sigma_i first falls below this level at i = 29; the coefficients |u_i^T b| for i > 30 have the
median 4.0e-4; the ratios are smallest near i = 17 and grow to more than 1e12 at the end."""

import math

import numpy as np

from _c3 import logaxes
from _svdc import problem
from mhb.figlib import WIDE, figure

A, X, BEX, B = problem()
U, S, Vt = np.linalg.svd(A)
C = np.abs(U.T @ B)
R = C / S
NOISE = np.linalg.norm(B - BEX) / 8
assert abs(np.linalg.norm(B - BEX) - 3.98e-3) < 5e-6 and abs(NOISE - 5.0e-4) < 5e-6
assert int(np.argmax(S < NOISE)) + 1 == 29
assert abs(np.median(C[30:]) - 4.0e-4) < 5e-6
assert int(np.argmin(R)) + 1 == 17 and R[-1] > 1e12 and R.max() < 1e14

ALT = ("A log plot against the index i from 1 to 64. The singular values fall steadily from about 1 to about "
       "10 to the -16 (a black line). The coefficients of b (accent dots) follow them down to about 10 to the "
       "-3 and then level off near the dashed noise line at 5 times 10 to the -4 from i about 29 on. Their "
       "ratios (hollow circles) stay near 1 for small i, then grow to more than 10 to the 12.")


@figure("c3-svdc-picard", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def picard(c):
    logaxes(c, 0, 66, -17, 14.5, xlabel="i", xticks=[1, 16, 32, 48, 64], yticks=[-16, -8, 0, 8],
            xlog=False, xticklabels=["1", "16", "32", "48", "64"])
    t = math.log10(NOISE)
    c.polyline([(0, t), (66, t)], color="ink", width=0.6, dash="dashed")
    c.label((65.5, t), r"\lVert e \rVert / 8", pos="below left", size="footnotesize", gap=2)
    c.polyline([(i + 1, math.log10(S[i])) for i in range(64)], color="ink", width=0.9)
    for i in range(64):
        c.point((i + 1, math.log10(R[i])), r=1.7, color="muted", hollow=True)
        c.point((i + 1, math.log10(C[i])), r=1.2, color="accent")
    c.label((48, math.log10(S[47])), r"\sigma_i", pos="below left", size="footnotesize", gap=3)
    c.label((40, math.log10(C[39])), r"\lvert u_i^{\mathsf T} b \rvert", pos="above", size="footnotesize",
            color="accent", gap=5)
    c.label((52, math.log10(R[51])), r"\lvert u_i^{\mathsf T} b \rvert / \sigma_i", pos="above left",
            size="footnotesize", color="muted", gap=4)
