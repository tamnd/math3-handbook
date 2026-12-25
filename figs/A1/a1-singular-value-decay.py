"""A1, Chapter 13, fig:singular-value-decay. The singular values of a picture fall fast; those of noise do not.

The picture is the 128 x 128 matrix of Section 13.7 (c13kit.picture, the file examples/A1/svd/testdata/picture.pgm).
The noise is a 128 x 128 matrix of grey values drawn at random, evenly from 0 to 255 (seed 13). For each the program
plots log10(sigma_k / sigma_1) against k. The picture has rank 66, so its curve stops there; the noise has full
rank. The method: numpy's SVD; the program checks the rank of the picture and its first singular values against the
Go test.
"""

import math

import numpy as np
from c13kit import picture

from mhb.figlib import WIDE, figure, style

P = np.linalg.svd(picture(), compute_uv=False)
RANK = int((P > 1e-10 * P[0]).sum())
assert RANK == 66 and abs(P[0] - 18710.6) < 0.1 and abs(P[1] - 3045.8) < 0.1
N = np.linalg.svd(np.random.default_rng(13).uniform(0, 255, (128, 128)), compute_uv=False)
assert int((N > 1e-10 * N[0]).sum()) == 128
LO = -5
ALT = ("Two falling sequences of points on a log scale against k from 1 to 128. The picture's values fall below 1e-2 "
       "of the first near k = 30, below 1e-3 near k = 60, and stop at k = 66. The noise values drop once to 1e-1 of "
       "the first and then fall slowly, to 1e-2 near k = 110 and to about 1e-4 at k = 128.")


@figure("a1-singular-value-decay", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def decay(c):
    c.axes(0, 128, LO, 0, xlabel="k", ylabel=r"\log_{10}(\sigma_k/\sigma_1)", origin=(0, LO),
           xticks=[1, 20, 40, 60, 80, 100, 128], yticks=list(range(LO, 1)), grid=True)
    for s, col, name, at in ((N, "muted", "noise", 100), (P, "accent", "picture", 40)):
        pts = [(k + 1, math.log10(v / s[0])) for k, v in enumerate(s) if v > 1e-10 * s[0]]
        c.path(pts, color=col, width=style.CTRL * 1.6)
        for p in pts[::3]:
            c.point(p, color=col, r=0.9)
        c.label(pts[at - 1], name, pos="above right", color=col, math=False)
    c.label((66, LO), r"\mathrm{rank}\ 66", pos="above right", size="footnotesize", color="accent")
    c.segment((66, LO), (66, math.log10(P[65] / P[0])), color="accent", width=style.CTRL, dash="dotted")
