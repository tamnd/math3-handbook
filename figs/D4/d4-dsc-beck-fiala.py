"""D4, Chapter 10, fig:dsc-beck-fiala. The floating coloring of thm:dsc-beck-fiala, one coordinate per curve.

The system has n = 12 points and m = 8 sets; each point lies in t = 5 sets, chosen as rng.sample(range(8), 5) with
rng = random.Random(1), point by point. The program runs the floating coloring as BeckFiala in
examples/D4/discrepancy does: start at x = 0; a set is active while more than t of its points float; each move goes
along the kernel vector of the active rows (reduced row echelon form with partial pivoting, the first free unknown
set to 1) until one more point reaches +1 or -1. The curves show each x_j against the move number k. The program
checks that each move keeps every active set sum at 0, that every point ends at +1 or -1, that the number of moves is
the caption's, and that the final discrepancy is at most 2t - 1 = 9, with the value the caption gives.
"""

import random
import numpy as np

from mhb.figlib import FULL, figure

N, M, T = 12, 8, 5
rng = random.Random(1)
SETS = [[] for _ in range(M)]
for j in range(N):
    for i in rng.sample(range(M), T):
        SETS[i].append(j)


def kernel(rows, p):
    r = [list(row) for row in rows]
    pivots, row = [], 0
    for col in range(p):
        if row == len(r):
            break
        best = max(range(row, len(r)), key=lambda i: abs(r[i][col]))
        if abs(r[best][col]) < 1e-9:
            continue
        r[row], r[best] = r[best], r[row]
        piv = r[row][col]
        r[row] = [v / piv for v in r[row]]
        for i in range(len(r)):
            if i != row and r[i][col] != 0:
                f = r[i][col]
                r[i] = [a - f * b for a, b in zip(r[i], r[row])]
        pivots.append(col)
        row += 1
    free = next(c for c in range(p) if c not in pivots)
    y = [0.0] * p
    y[free] = 1.0
    for i, col in enumerate(pivots):
        y[col] = -r[i][free]
    return y


x = [0.0] * N
fixed = [False] * N
PATH = [list(x)]
while not all(fixed):
    fl = [j for j in range(N) if not fixed[j]]
    pos = {j: k for k, j in enumerate(fl)}
    active = [s for s in SETS if sum(1 for j in s if not fixed[j]) > T]
    rows = [[1.0 if j in s else 0.0 for j in fl] for s in active]
    y = kernel(rows, len(fl))
    step = min(((1 if v > 0 else -1) - x[j]) / v for j, v in zip(fl, y) if abs(v) > 1e-12)
    before = [sum(x[j] for j in s) for s in active]
    for j, v in zip(fl, y):
        x[j] += step * v
    assert all(abs(sum(x[j] for j in s) - b) < 1e-9 for s, b in zip(active, before))
    for j in fl:
        if abs(x[j]) > 1 - 1e-9:
            x[j], fixed[j] = (1.0 if x[j] > 0 else -1.0), True
    PATH.append(list(x))
MOVES = len(PATH) - 1
COLOR = [int(v) for v in x]
DISC = max(abs(sum(COLOR[j] for j in s)) for s in SETS)
assert all(abs(v) == 1 for v in COLOR)
assert MOVES == 11 and DISC == 6, (MOVES, DISC)
assert DISC <= 2 * T - 1 and all(sum(1 for s in SETS if j in s) == T for j in range(N))
assert np.allclose(PATH[0], 0)

ALT = ("A plot of twelve curves against the move number k, from 0 to 11, with the vertical axis from -1 to 1. "
       "All curves start at 0. At each move the curves change linearly, and at least one more curve reaches 1 or -1 "
       "and stays there. At the end every curve is at 1 or -1.")


@figure("d4-dsc-beck-fiala", size=(FULL, 2.3), aspect="auto", alt=ALT)
def beck_fiala(c):
    c.axes(0, MOVES + 0.4, -1.15, 1.15, xlabel="k", ylabel="", xticks=list(range(MOVES + 1)),
           yticks=[-1, -0.5, 0, 0.5, 1], yticklabels=["-1", "-0.5", "0", "0.5", "1"], origin=(0, -1.15))
    c.segment((0, 1), (MOVES, 1), color="light", width=0.5)
    c.segment((0, -1), (MOVES, -1), color="light", width=0.5)
    c.segment((0, 0), (MOVES, 0), color="light", width=0.5)
    for j in range(N):
        c.polyline([(k, PATH[k][j]) for k in range(MOVES + 1)], color="accent", width=0.9)
        done = next(k for k in range(MOVES + 1) if abs(PATH[k][j]) == 1)
        c.point((done, PATH[done][j]), color="accent", r=1.6)
