"""C3, Chapter 9, fig:cit-omega. The spectral radius of SOR against omega for the model problem with m = 15, 31
and 63, h = 1/(m + 1), from Young's formula with mu = cos(pi h).

The points on the curve of m = 15 are the largest absolute eigenvalues of the SOR matrix, computed with numpy; the
program checks that they agree with the formula to 1e-6. The minima are at omega = 1.67, 1.82 and 1.91, where rho
is omega - 1."""

import math

import numpy as np

from _cit import optimal_omega, sor_matrix, young_radius
from mhb.figlib import WIDE, figure

MS = (15, 31, 63)
MUS = {m: math.cos(math.pi / (m + 1)) for m in MS}
OPT = {m: optimal_omega(MUS[m]) for m in MS}
assert [round(OPT[m], 2) for m in MS] == [1.67, 1.82, 1.91]
PTS = []
for w in (1.0, 1.3, 1.5, 1.6, 1.75, 1.9):
    r = max(abs(np.linalg.eigvals(sor_matrix(15, w))))
    assert abs(r - young_radius(MUS[15], w)) < 1e-6, (w, r)
    PTS.append((w, r))

ALT = ("Three curves of the spectral radius of SOR against omega from 1 to 2, for m = 15, 31 and 63. Each curve "
       "falls slowly from near 1 at omega = 1, then steeply to a sharp corner, and rises along the line omega - 1 "
       "to 1 at omega = 2. The corners are at omega 1.67, 1.82 and 1.91, lower and further left for the smaller "
       "grid. Dots on the curve of m = 15 are computed eigenvalues.")


@figure("c3-cit-omega", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def omega(c):
    c.axes(1, 2.03, 0.55, 1.02, xlabel=r"\omega", ylabel=r"\rho(G_\omega)", xticks=[1, 1.25, 1.5, 1.75, 2],
           yticks=[0.6, 0.8, 1], xticklabels=["1", "1.25", "1.5", "1.75", "2"], yticklabels=["0.6", "0.8", "1"],
           origin=(1, 0.55), zero="", grid=True, over=0.03)
    ws = [1 + t / 800 for t in range(800)]
    for m, col in zip(MS, ("series1", "series2", "series3")):
        c.polyline([(w, young_radius(MUS[m], w)) for w in ws if young_radius(MUS[m], w) >= 0.55], color=col,
                   width=0.9)
        c.point((OPT[m], OPT[m] - 1), r=1.8, color=col)
        at = (OPT[m], OPT[m] - 1) if m < 63 else (OPT[m] - 0.03, OPT[m] - 1.04)
        c.label(at, rf"m = {m}", pos="below right" if m < 63 else "left", size="footnotesize", color=col, gap=3)
    for p in PTS:
        c.point(p, r=1.4, color="series1", hollow=True)
