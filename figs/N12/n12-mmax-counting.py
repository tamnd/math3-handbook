"""N12, Chapter 9, fig:mmax-counting. Bracketing the counting function of the unit square.

The Dirichlet eigenvalues of a square of side s are (pi/s)^2 (j^2 + k^2) with j, k >= 1, the Neumann eigenvalues
the same with j, k >= 0. For the unit square cut into m^2 squares of side 1/m, N_D is m^2 times the Dirichlet count
of a piece and N_N is m^2 times its Neumann count. (a) m = 2 and (b) m = 4: N_D, the Dirichlet count N of the unit
square and N_N for lambda in [0, 400], with Weyl's term lambda/(4 pi) dashed. The program checks
N_D <= N <= (Neumann count of the square) <= N_N on a grid, and N_D = N = 4 just above 8 pi^2 for m = 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LMAX = 400


def eigs(side, start, copies):
    s = (math.pi / side) ** 2
    vals = [s * (j * j + k * k) for j in range(start, 40) for k in range(start, 40)]
    return sorted(v for v in vals if v < 2 * LMAX for _ in range(copies))


def count(vals, lam):
    return sum(1 for v in vals if v < lam)


SQ_D, SQ_N = eigs(1, 1, 1), eigs(1, 0, 1)
PIECES = {m: (eigs(1 / m, 1, m * m), eigs(1 / m, 0, m * m)) for m in (2, 4)}
for m, (nd, nn) in PIECES.items():
    for lam in np.linspace(0.5, LMAX, 800):
        assert count(nd, lam) <= count(SQ_D, lam) <= count(SQ_N, lam) <= count(nn, lam)
lam = 8 * math.pi ** 2 + 0.1
assert count(PIECES[2][0], lam) == 4 and count(SQ_D, lam) == 4
assert count(PIECES[4][1], LMAX) == 64 and count(PIECES[4][0], LMAX) == 16
assert count(PIECES[2][0], LMAX) == 24 and count(SQ_D, LMAX) == 26 and count(PIECES[2][1], LMAX) == 52
assert all(count(SQ_D, t) <= t / (4 * math.pi) for t in np.linspace(1, LMAX, 800))


def steps(vals):
    pts, n = [(0.0, 0)], 0
    for v in vals:
        if v >= LMAX:
            break
        pts += [(v, n), (v, n + 1)]
        n += 1
    pts.append((float(LMAX), n))
    return pts


ALT = ("Two panels of three increasing staircases against lambda from 0 to 400 with a dashed line lambda/(4 pi) "
       "rising to 32. Left, four pieces: the lowest staircase N_D jumps to 4 at 79 and reaches 24, the middle one "
       "is the Dirichlet count of the square, below the dashed line and reaches 26, and the highest N_N reaches 52. "
       "Right, sixteen pieces: N_D is 0 up to 316 and then 16, and N_N jumps to 16 at 0 and reaches 64.")

COLS = ("series1", "series2", "series3")


@figure("n12-mmax-counting", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def counting(a, b):
    for p, m, ymax in ((a, 2, 55), (b, 4, 66)):
        nd, nn = PIECES[m]
        p.axes(0, LMAX, 0, ymax, xlabel="\\lambda", ylabel="", xticks=[100, 200, 300, 400],
               yticks=[10, 20, 30, 40, 50, 60][: ymax // 10], over=15)
        p.function(lambda t: t / (4 * math.pi), 0, LMAX, n=20, color="muted", width=0.6, dash="dashed")
        for vals, col in zip((nd, SQ_D, nn), COLS):
            p.curve(steps(vals), color=col, width=0.8)
        p.label((LMAX, count(nd, LMAX)), "N_D", pos="below right", size="scriptsize", color=COLS[0])
        p.label((LMAX, count(SQ_D, LMAX)), "N", pos="above right", size="scriptsize", color=COLS[1])
        p.label((LMAX, count(nn, LMAX)), "N_N", pos="right", size="scriptsize", color=COLS[2])
    a.caption = r"four pieces of side $\frac12$"
    b.caption = r"sixteen pieces of side $\frac14$"
