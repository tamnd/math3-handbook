"""A1, Chapter 13, fig:eckart-young-error. The error of the best approximation of rank k of the picture.

The picture is the 128 x 128 matrix of Section 13.7. For k = 0, ..., 66 the program plots the spectral error
|A - A_k| / |A| = sigma_{k+1} / sigma_1 and the Frobenius error |A - A_k|_F / |A|_F, the square root of the sum of the
squares of the dropped singular values over the whole sum. The points k = 1, 5, 20, 50 of fig:compression-ranks are
marked. The errors are in percent. The method: the program computes both errors from the matrices A - A_k at the marked k and checks them
against the formulas of Eckart-Young.
"""

import numpy as np
from c13kit import picture

from mhb.figlib import WIDE, figure, style

A = picture()
U, S, Vt = np.linalg.svd(A)
S = np.where(S > 1e-10 * S[0], S, 0.0)
TOTAL = np.sqrt((S ** 2).sum())
SPEC = [S[k] / S[0] if k < 128 else 0.0 for k in range(67)]
FROB = [np.sqrt((S[k:] ** 2).sum()) / TOTAL for k in range(67)]
MARK = (1, 5, 20, 50)
for k in MARK:
    E = A - U[:, :k] @ np.diag(S[:k]) @ Vt[:k]
    assert np.isclose(np.linalg.norm(E, 2) / S[0], SPEC[k], atol=1e-9)
    assert np.isclose(np.linalg.norm(E, "fro") / TOTAL, FROB[k], atol=1e-9)
assert FROB[66] < 1e-9
ALT = ("Two falling curves against k from 0 to 66: the Frobenius error starts at 1 and the spectral error starts at "
       "1; after k = 1 both are below 0.3 and they fall toward 0, the Frobenius curve above the spectral one. Points "
       "at k = 1, 5, 20, 50 are marked.")


@figure("a1-eckart-young-error", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def error(c):
    c.axes(0, 66, 0, 30, xlabel="k", ylabel=r"\%", xticks=[0, 1, 5, 10, 20, 30, 40, 50, 60, 66],
           xticklabels=["", "1", "5", "10", "20", "30", "40", "50", "60", "66"], yticks=[0, 10, 20, 30],
           grid=True, over=1.5)
    for val, col, name, at in ((FROB, "muted", r"100\,\lVert A - A_k\rVert_F / \lVert A\rVert_F", 14),
                               (SPEC, "accent", r"100\,\lVert A - A_k\rVert / \lVert A\rVert", 30)):
        pts = [(k, 100 * v) for k, v in enumerate(val) if k >= 1]
        c.path(pts, color=col, width=style.CTRL * 1.6)
        for k in MARK:
            c.point((k, 100 * val[k]), color=col, r=1.2)
        c.label(pts[at - 1], name, pos="above right", color=col, size="footnotesize", gap=8)
