"""N12, Chapter 10, fig:schr-radial. The effective potentials of hydrogen and the levels sorted by l.

(a) -1/r + l(l+1)/r^2 for l = 0, 1, 2 on 0 < r <= 40, with the levels -1/(4n^2) for n = 1, 2, 3 dashed; the minimum
for l >= 1 is -1/(4 l (l+1)) at r = 2 l (l+1). (b) The levels -1/(4n^2) for n <= 4 in the columns l = 0, 1, 2, 3:
the level n appears for l < n, and the column l carries the multiplicity 2l + 1. The program checks the minima on a
grid and that the multiplicities in a row n add up to n^2.
"""

import numpy as np

from mhb.figlib import FULL, figure


def veff(l, r):
    return -1 / r + l * (l + 1) / r ** 2


GRID = np.linspace(0.5, 100, 199001)
for l in (1, 2, 3):
    v = veff(l, GRID)
    assert abs(v.min() + 1 / (4 * l * (l + 1))) < 1e-9
    assert abs(GRID[v.argmin()] - 2 * l * (l + 1)) < 1e-3
for n in range(1, 8):
    assert sum(2 * l + 1 for l in range(n)) == n * n

ALT = ("Two panels. Left: against r from 0 to 40, three curves: -1/r falling to minus infinity at 0, -1/r + 2/r^2 "
       "with a minimum -1/8 at r = 4, and -1/r + 6/r^2 with a minimum -1/24 at r = 12; dashed horizontal lines at "
       "-1/4, -1/16 and -1/36. Right: four columns l = 0, 1, 2, 3 with short bars at the heights -1/(4n^2); the "
       "column l = 0 has bars for n = 1 to 4, the column l = 3 only for n = 4, and the columns are labelled with the "
       "multiplicities 1, 3, 5, 7. The sum over each level is written at its right end: 1, 4, 9 and 16.")

COLS = ("series1", "series2", "series3", "series4")
DASH = ("solid", "dashed", "dotted", "dash dot")


@figure("n12-schr-radial", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def radial(a, b):
    a.axes(0, 40, -0.3, 0.12, xlabel="r", ylabel="", xticks=[4, 12, 20, 30, 40],
           yticks=[-0.25, -0.125, 0], yticklabels=["-\\tfrac14", "-\\tfrac18", "0"], origin=(0, -0.3),
           over=0.02)
    a.segment((0, 0), (40, 0), color="muted", width=0.4)
    for n in (1, 2, 3):
        y = -1 / (4 * n * n)
        a.segment((0, y), (40, y), color="muted", width=0.5, dash="dashed")
        a.label((40, y), f"n = {n}", pos="right", size="scriptsize", color="muted")
    for l in (0, 1, 2):
        r0 = {0: 3.34, 1: 1.68, 2: 4.05}[l]
        a.function(lambda r, l=l: veff(l, r), r0, 40, n=300, color=COLS[l], width=0.8, dash=DASH[l])
        if l:
            a.point((2 * l * (l + 1), -1 / (4 * l * (l + 1))), color=COLS[l], r=1.3)
    a.label((5.5, -0.205), "\\ell = 0", pos="right", size="scriptsize", color=COLS[0])
    a.label((4, -0.125), "\\ell = 1", pos="below", size="scriptsize", color=COLS[1])
    a.label((4.6, 0.09), "\\ell = 2", pos="right", size="scriptsize", color=COLS[2])
    b.axes(-0.6, 3.6, -0.27, 0.0, xlabel="\\ell", ylabel="", xticks=[0, 1, 2, 3],
           yticks=[-0.25, -0.0625], yticklabels=["-\\tfrac14", "-\\tfrac1{16}"], origin=(-0.6, -0.27), over=0.03)
    for l in range(4):
        for n in range(l + 1, 5):
            y = -1 / (4 * n * n)
            b.segment((l - 0.3, y), (l + 0.3, y), color=COLS[l], width=1.0)
        b.label((l, -0.2), f"{2 * l + 1}", pos="center", size="scriptsize", color=COLS[l])
    for n in range(1, 5):
        b.label((n - 0.7, -1 / (4 * n * n)), f"{n * n}", pos="right", size="scriptsize", color="muted")
    a.caption = r"$-\frac1r + \frac{\ell(\ell + 1)}{r^2}$"
    b.caption = r"the levels by $\ell$"
