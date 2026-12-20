"""C5, Chapter 9, fig:spc-digits. The 1797 digits of Alpaydin and Kaynak (examples/C5/data/digits8x8.csv) with the
10-nearest-neighbour graph on the raw grey levels. Left: the twelve least eigenvalues of L_sym. Right: the counts
of each digit (columns) in each cluster of spectral clustering with k = 10 (rows, seed 1, 20 runs), with the
clusters ordered by their most common digit. The program checks 12339 edges, the eigenvalues of the text, the
largest jump after the eleventh eigenvalue to 0.0548, the adjusted Rand index 0.8192, the 202 misplaced images, the
clusters of 98, 57 and 27 ones and the digits they share them with, and the 7 clusters of at least 90 percent of
one digit."""

import numpy as np

from _spc import Rng, ari, components, contingency, digits, edges, knn, lsym, misplaced, njw, smallest
from mhb.figlib import FULL, figure

X, Y = digits()
assert X.shape == (1797, 64)
W = knn(X, 10)
assert (edges(W), components(W)) == (12339, 1)
EV, U = smallest(lsym(W))
EV = np.abs(EV[:12])
assert [round(v, 4) for v in EV[:11]] == [0.0, 0.0028, 0.0061, 0.008, 0.0092, 0.0121, 0.0127, 0.0184, 0.0208,
                                          0.0337, 0.0373]
JUMP = np.diff(EV)
assert round(EV[11], 4) == 0.0548 and np.argmax(JUMP) == 10
assert [round(JUMP[8], 4), round(JUMP[9], 4)] == [0.013, 0.0035]
LAB, _ = njw(Rng(1), W, 10, 20, U=U)
assert round(ari(LAB, Y), 4) == 0.8192 and misplaced(LAB, Y) == 202
C = contingency(LAB, Y)
ROWS = sorted(range(10), key=lambda r: (int(np.argmax(C[r])), -C[r].max()))
C = C[ROWS]
ONES = sorted([r for r in range(10) if C[r, 1] >= 9], key=lambda r: -C[r, 1])
assert [C[r, 1] for r in ONES] == [98, 57, 27]
SHARE = sorted(int(np.argmax(np.where(np.arange(10) == 1, -1, C[r]))) for r in ONES)
assert SHARE == [3, 8, 9], SHARE                  # the ones share their clusters with threes, eights and nines
assert sum(C[r].max() >= 0.9 * C[r].sum() for r in range(10)) == 7

ALT = ("Two panels. Left: twelve eigenvalues rising slowly from 0 to about 0.037 over the first eleven positions, "
       "then a larger step to 0.055 at the twelfth. Right: a table of ten rows and ten columns of counts, shaded "
       "by size. Most rows have one large count on a diagonal pattern, but the ones are spread over three rows, "
       "together with the eights, the nines and the threes.")


@figure("c5-spc-digits", size=(FULL, 2.7), panels=2, aspect="auto", share=False, ratios=(1, 1.35), alt=ALT)
def digits_figure(a, b):
    a.axes(0, 12.8, 0, 0.056, xlabel="j", ylabel=r"\lambda_j", xticks=[1, 5, 10, 12], yticks=[0.02, 0.04],
           over=0.005)
    a.path([(j + 1, v) for j, v in enumerate(EV)], color="accent", width=0.6)
    for j, v in enumerate(EV):
        a.point((j + 1, v), color="accent", r=1.4)
    a.caption = "eigenvalues of $L_{\\mathrm{sym}}$"
    b.view(-1.2, 10.1, -0.2, 11.2)
    top = C.max()
    for r in range(10):
        for d in range(10):
            x0, y0 = d, 9 - r
            n = int(C[r, d])
            if n:
                b.polygon([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], color=None,
                          fill=f"accent!{max(6, int(70 * n / top))}")
                b.text((x0 + 0.5, y0 + 0.5), str(n), size="scriptsize")
        b.text((-0.5, 9 - r + 0.5), str(r + 1), size="scriptsize")
    for d in range(10):
        b.text((d + 0.5, 10.5), str(d), size="scriptsize")
    b.path([(0, 0), (10, 0), (10, 10), (0, 10)], color="muted", width=0.4, closed=True)
    b.caption = "clusters (rows) against digits (columns)"
