"""N9, Chapter 3, fig:plp-relax. The error of relaxation against the number of sweeps, for three factors.

The square with the top side at 1 and the other sides at 0, f = 0, N = 32, start 0. The error is the largest
difference from the solution of the five-point equations, which 600 sweeps with the factor 1.82 give up to rounding. The
program checks that the sweep counts for the tolerance 1e-10 are those of the text: 626 for 1.5 and 137 for 1.82.
"""

import math

from mhb.figlib import WIDE, figure

N, SHOWN = 32, 300
FACTORS = ((1.0, "series1"), (1.5, "series2"), (1.82, "series3"))


def start():
    u = [[0.0] * (N + 1) for _ in range(N + 1)]
    for i in range(1, N):
        u[i][N] = 1.0
    return u


def sweep(u, w):
    worst = 0.0
    for i in range(1, N):
        a, b, m = u[i - 1], u[i + 1], u[i]
        for j in range(1, N):
            d = (a[j] + b[j] + m[j - 1] + m[j + 1]) / 4 - m[j]
            m[j] += w * d
            if abs(d) > worst:
                worst = abs(d)
    return worst


EXACT = start()
for _ in range(600):
    last = sweep(EXACT, 1.82)
assert last < 1e-14 and abs(EXACT[N // 2][N // 2] - 0.25) < 1e-12


def error(u):
    return max(abs(u[i][j] - EXACT[i][j]) for i in range(1, N) for j in range(1, N))


CURVES = {}
for w, _ in FACTORS:
    grid, errs, count = start(), [], None
    errs.append(error(grid))
    for k in range(1, 627 if w == 1.5 else SHOWN + 1):
        d = sweep(grid, w)
        if count is None and d <= 1e-10:
            count = k
        if k <= SHOWN:
            errs.append(error(grid))
    assert count == {1.0: None, 1.5: 626, 1.82: 137}[w]
    CURVES[w] = errs
FLOOR = -10.6

ALT = ("A graph of the largest error on a logarithmic scale from 1 down to 10^-10, against the number of sweeps from "
       "0 to 300. The curve for the factor 1 falls slowly, to about 0.03. The curve for 1.5 falls along a straight "
       "line to a little below 10^-4. The curve for 1.82 falls steeply and reaches 10^-10 near 150 sweeps.")


@figure("n9-plp-relax", size=(WIDE * 0.9, 2.3), aspect="auto", alt=ALT)
def relax(c):
    c.axes(0, SHOWN / 20, FLOOR, 0.6, xlabel=r"\text{sweeps}", ylabel="", xticks=[5, 10, 15], xticklabels=["100", "200", "300"],
           yticks=[0, -5, -10],
           yticklabels=["1", "10^{-5}", "10^{-10}"], origin=(0, FLOOR), over=0.8, zero="0")
    spots = {1.0: (200, "above"), 1.5: (230, "below left"), 1.82: (75, "below left")}
    for w, color in FACTORS:
        pts = [(k / 20, math.log10(e)) for k, e in enumerate(CURVES[w]) if e > 0 and math.log10(e) >= FLOOR]
        c.path(pts, color=color, width=1.1)
        k, pos = spots[w]
        c.label((k / 20, math.log10(CURVES[w][k])), rf"\omega = {w:g}", pos=pos, size="scriptsize", color=color, gap=4)
