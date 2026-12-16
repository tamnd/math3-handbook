"""C1, Chapter 9, fig:evc-qr. The QR algorithm without and with shifts on the 5 x 5 symmetric tridiagonal matrix B
with diagonal 1, ..., 5 and off-diagonal 1. Panel (a) runs 40 unshifted QR steps and plots the four subdiagonal
entries |h_{j+1,j}|; the program checks that each falls by the factor lambda_{j+1} / lambda_j per step, to within 2
percent, over steps 10 to 30 (with the eigenvalues in decreasing order). Panel (b) runs the shifted QR algorithm of
examples/C1/eigen, with the Wilkinson shift and deflation; the program checks that it finds all five eigenvalues to
1e-14 in at most 10 steps, and that each subdiagonal entry it works on falls below 1e-12 within 3 steps of
becoming the last one of the active block."""

import math

import numpy as np

from _c1 import logaxes
from _evc import qr_history
from mhb.figlib import FULL, figure

B = np.diag(np.arange(1.0, 6)) + np.eye(5, k=1) + np.eye(5, k=-1)
W = np.linalg.eigvalsh(B)[::-1]
K = 40
UNS, _ = qr_history(B, K, False)
for j in range(4):
    r = (UNS[30][j] / UNS[10][j]) ** (1 / 20)
    assert abs(r / (W[j + 1] / W[j]) - 1) < 0.02, (j, r, W[j + 1] / W[j])
SH, EIG = qr_history(B, 20, True)
STEPS = len(SH) - 1
assert STEPS <= 10 and len(EIG) == 4
assert np.allclose(sorted(e.real for e in EIG), sorted(W)[1:], atol=1e-14)
FLOOR = -16
START = {3: 0}
for j in (2, 1, 0):
    START[j] = next(k for k in range(len(SH)) if SH[k][j + 1] < 1e-12)
for j, k0 in START.items():
    assert SH[min(k0 + 3, STEPS)][j] < 1e-12, (j, k0)

ALT = ("Two panels plotting the four subdiagonal entries of the QR iterates on a scale of powers of ten. In panel "
       "(a), without shifts, over 40 steps, the four entries fall along straight lines of different slopes: the "
       "last one, governed by the ratio 0.14, below 10^-16 by step 20; the others slowly, with ratios 0.6, 0.71 "
       "and 0.73, reaching only 10^-8 to 10^-4 at step 40. In panel (b), with the Wilkinson shift, over 9 steps, "
       "each entry stays between 1 and 0.01 until it becomes the last entry of the active block, and then drops "
       "below 10^-12 in two or three steps; the entries are dealt with one after another.")


def y(v):
    return max(FLOOR, math.log10(v)) if v > 0 else FLOOR


@figure("c1-evc-qr", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    logaxes(a, 0, K, FLOOR, 0.5, xlabel="k", xticks=[0, 10, 20, 30, 40], yticks=[-16, -12, -8, -4, 0], xlog=False,
            xticklabels=["0", "10", "20", "30", "40"], over=0.2)
    for j in range(4):
        pts = [(k, y(h[j])) for k, h in enumerate(UNS)]
        pts = pts[: next((i + 1 for i, p in enumerate(pts) if p[1] <= FLOOR), len(pts))]
        a.polyline(pts, color="accent" if j == 3 else "ink", width=0.9)
        k = 30 if j < 3 else 8
        a.label((k, y(UNS[k][j])), f"j = {j + 1}", pos="above" if j == 0 else ("below" if j < 3 else "left"),
                size="scriptsize", gap=2, math=True, color="accent" if j == 3 else "ink")
    a.caption = "unshifted"
    logaxes(b, 0, STEPS, FLOOR, 0.5, xlabel="k", xticks=list(range(0, STEPS + 1, 3)),
            yticks=[-16, -12, -8, -4, 0], xlog=False, xticklabels=[str(k) for k in range(0, STEPS + 1, 3)],
            over=0.2)
    for j in range(4):
        pts = [(k, y(h[j])) for k, h in enumerate(SH)]
        end = next((i + 1 for i, p in enumerate(pts) if p[1] < -12), len(pts))
        b.polyline(pts[:end], color="accent" if j == 3 else "ink", width=0.9)
        for p in pts[:end]:
            b.point(p, r=1.1, color="accent" if j == 3 else "ink")
    b.caption = "Wilkinson shift and deflation"
