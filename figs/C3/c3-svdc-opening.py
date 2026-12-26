"""C3, Chapter 5, fig:svdc-opening. The singular values of the blurring matrix A of order 64 with s = 3
(examples/C3/svd.Blur), computed in double precision, on a log scale. Dots: A as stored. Circles: A with each entry
multiplied by 1 + 2^-53 r, r uniform in (-1, 1) (seed 1), a change of the size of one rounding. The two sets agree
to 2 percent down to sigma_60 and some values beyond differ by several percent or more; the last values level off
near 5e-17. How much each of the last values moves depends on the rounding of the linear algebra library. The
dashed line is 64 eps sigma_1; 57 values lie above it and 44 above 10^-8."""

import math

import numpy as np

from _c3 import logaxes
from _svdc import EPS, blur
from mhb.figlib import WIDE, figure

A = blur()
S = np.linalg.svd(A, compute_uv=False)
rng = np.random.default_rng(1)
S2 = np.linalg.svd(A * (1 + 2.0 ** -53 * rng.uniform(-1, 1, A.shape)), compute_uv=False)
TOL = 64 * EPS * S[0]
assert abs(S[0] - 0.9903) < 1e-4 and int(np.sum(S > TOL)) == 57 and int(np.sum(S > 1e-8)) == 44
assert 1.5e-16 < S[60] < 3e-16 and np.all(S[61:] < 1.5e-16) and np.all(S[61:] > 2e-17)
REL = np.abs(S2 / S - 1)
assert np.all(REL[:60] < 0.02) and 0.03 < REL[60:].max() < 1
FAC = S[29:60] / S[30:61]     # sigma_30/sigma_31 up to sigma_60/sigma_61
assert 1.7 < FAC[0] < 1.85 and 3.7 < FAC.max() < 4 and np.all(np.diff(FAC[:30]) > 0)

ALT = ("A plot on a log scale of the 64 singular values of the blurring matrix against their index. The dots fall "
       "from about 1 at index 1, slowly at first and then by a factor per index that grows from about 1.8 to "
       "almost 4, to about 2 times 10^-16 at index 61, and then level off near 5 times 10^-17. Grey "
       "circles for a matrix changed by one rounding sit on the dots down to index 60 and differ from some of them by "
       "several percent or more beyond. A dashed line at about 1.4 times 10^-14 has 57 dots above it.")


@figure("c3-svdc-opening", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def opening(c):
    logaxes(c, 0, 66, -17.5, 0.5, xlabel="i", ylabel=r"\sigma_i", xticks=[1, 16, 32, 48, 64],
            yticks=[-16, -12, -8, -4, 0], xlog=False, xticklabels=["1", "16", "32", "48", "64"])
    for i in range(64):
        c.point((i + 1, math.log10(S2[i])), r=1.9, color="muted", hollow=True)
        c.point((i + 1, math.log10(S[i])), r=1.1, color="accent")
    t = math.log10(TOL)
    c.polyline([(0, t), (66, t)], color="ink", width=0.6, dash="dashed")
    c.label((8, t), r"64 \, \varepsilon_{\mathrm{mach}} \sigma_1", pos="above", size="footnotesize", gap=3)
    c.label((57, math.log10(S[56])), r"\sigma_{57}", pos="above right", size="footnotesize", gap=3)
