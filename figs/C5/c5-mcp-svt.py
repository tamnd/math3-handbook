"""C5, Chapter 12, fig:mcp-svt. The 64 singular values of P_Omega(Y), the centred digits with the entries hidden by
the mask of seed 12 at the fraction 1/2 set to zero, and their soft and hard thresholds at lam_3 = lam_max 0.7^3,
the third penalty of the path. The program checks lam_max = 308.75, lam_3 = 105.90 and that 33 singular values
exceed lam_3."""

import numpy as np

from _mcp import centre, digits, grid, mask
from mhb.figlib import FULL, figure

X, _ = digits()
M = mask(12, X.shape, 0.5)
_, Y = centre(X, M)
S = np.linalg.svd(np.where(M, Y, 0), compute_uv=False)
LAM = grid(Y, M)[2]
assert round(S[0], 2) == 308.75 and round(LAM, 2) == 105.90
K = int((S > LAM).sum())
assert K == 33
SOFT = np.maximum(S - LAM, 0)
HARD = np.where(S > LAM, S, 0)

ALT = ("Three sequences over the index from 1 to 64. The singular values fall from 309 to near 0. A dashed line "
       "marks the threshold 106. Hard thresholding keeps the first 33 values and sets the rest to zero. Soft "
       "thresholding moves the first 33 down by 106, from 203 to near 0, and sets the rest to zero.")


@figure("c5-mcp-svt", size=(FULL, 2.3), aspect="auto", alt=ALT)
def svt(c):
    c.axes(0, 66, 0, 330, xlabel="i", ylabel=r"\sigma_i", xticks=[1, 16, 33, 48, 64], yticks=[100, 200, 300],
           zero="", over=1.0)
    c.segment((0, LAM), (64, LAM), color="muted", width=0.5, dash="dashed")
    c.label((64, LAM), r"\lambda", pos="right", color="muted", size="scriptsize")
    for i, (s, h, t) in enumerate(zip(S, HARD, SOFT), start=1):
        c.point((i, s), color="ink", hollow=True, r=1.2)
        if h > 0:
            c.point((i, h), color="series2", r=0.8)
        c.point((i, t), color="series1", r=1.2)
    c.text((40, 135), "singular values", pos="right", size="scriptsize")
    c.text((9, 230), "hard", pos="right", color="series2", size="scriptsize")
    c.text((4, 60), "soft", pos="center", color="series1", size="scriptsize")
