"""N12, Chapter 11, fig:trid-ky-fan. Ky Fan's inequality for two random 8 x 8 matrices.

A and B are real 8 x 8 matrices with independent standard normal entries (seed 11). (a) The singular values of A,
B and A + B against n. (b) The partial sums of s_n(A + B) and of s_n(A) + s_n(B) against k. The program checks Ky
Fan's inequality for every k, that it is strict for k < 8 here, and that the sum at k = 1 is the triangle inequality
for the operator norm.
"""

import numpy as np

from mhb.figlib import FULL, figure

RNG = np.random.default_rng(11)
A = RNG.standard_normal((8, 8))
B = RNG.standard_normal((8, 8))
SA = np.linalg.svd(A, compute_uv=False)
SB = np.linalg.svd(B, compute_uv=False)
SC = np.linalg.svd(A + B, compute_uv=False)
PC = np.cumsum(SC)
PAB = np.cumsum(SA + SB)
assert np.all(PC <= PAB + 1e-12)
assert np.all(PC[:7] < PAB[:7] - 1e-3)
assert np.isclose(SC[0], np.linalg.norm(A + B, 2)) and SC[0] <= SA[0] + SB[0]
TOP = float(np.ceil(max(SA[0], SB[0], SC[0])))
TOP2 = float(4 * np.ceil(PAB[-1] / 4))

ALT = ("Two panels. Left: three decreasing sequences of eight dots joined by segments, the singular values of A, B and "
       "A + B. Right: two increasing broken lines over k from 1 to 8; the solid one, for A + B, stays below the "
       "dashed one, for the sums of the singular values of A and B.")


@figure("n12-trid-ky-fan", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def kyfan(a, b):
    ns = np.arange(1, 9)
    a.axes(0, 8.6, 0, TOP, xlabel="n", ylabel="s_n", xticks=list(range(1, 9)), yticks=None, over=0.2)
    for s, col, lab in ((SA, "series1", "A"), (SB, "series2", "B"), (SC, "series4", "A + B")):
        pts = list(zip(ns, s))
        a.curve(pts, color=col, width=0.5)
        for p in pts:
            a.point(p, color=col, r=1.0)
        a.label(pts[0], lab, pos="above right" if lab == "A + B" else "left", size="scriptsize", color=col)
    b.axes(0, 8.6, 0, TOP2, xlabel="k", ylabel="", xticks=list(range(1, 9)), yticks=None, over=0.2)
    b.curve(list(zip(ns, PAB)), color="series3", dash="dashed")
    b.curve(list(zip(ns, PC)), color="series4")
    a.caption = r"$s_n(A)$, $s_n(B)$, $s_n(A + B)$"
    b.caption = r"partial sums"
