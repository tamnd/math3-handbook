"""N11, Chapter 9, fig:edg-opening. A plate of 16 x 16 random grains and the level lines of its temperature.

A finite volume grid with 8 cells per grain, u = 0 on the left, u = 1 on the right, no flux below and above. The
program checks the residual, the bounds 0 < u < 1 and that each level line goes from the lower side to the upper side.
"""

import random

import numpy as np

from mhb.figlib import FULL, figure

M, N = 16, 128
TOSS = random.Random(11)
GRAIN = [[9.0 if TOSS.random() < 0.5 else 1.0 for _ in range(M)] for _ in range(M)]  # GRAIN[row][column]
K = np.kron(np.array(GRAIN), np.ones((N // M, N // M)))
E = 2 * K[:, 1:] * K[:, :-1] / (K[:, 1:] + K[:, :-1])
F = 2 * K[1:] * K[:-1] / (K[1:] + K[:-1])


def balance(u):
    """The heat that leaves each cell, for the temperature 0 on the left and on the right side."""
    w = np.zeros_like(u)
    w[:, 0] = 2 * K[:, 0] * u[:, 0]
    w[:, -1] = 2 * K[:, -1] * u[:, -1]
    d = E * (u[:, 1:] - u[:, :-1])
    w[:, 1:] += d
    w[:, :-1] -= d
    d = F * (u[1:] - u[:-1])
    w[1:] += d
    w[:-1] -= d
    return w


RHS = np.zeros((N, N))
RHS[:, -1] = 2 * K[:, -1]
DIAG = np.zeros((N, N))
DIAG[:, 0] += 2 * K[:, 0]
DIAG[:, -1] += 2 * K[:, -1]
DIAG[:, 1:] += E
DIAG[:, :-1] += E
DIAG[1:] += F
DIAG[:-1] += F
U, R = np.zeros((N, N)), RHS.copy()
Z = R / DIAG
Q, RHO = Z.copy(), (R * Z).sum()
for STEP in range(6000):
    W = balance(Q)
    A = RHO / (Q * W).sum()
    U += A * Q
    R -= A * W
    Z = R / DIAG
    OLD, RHO = RHO, (R * Z).sum()
    if RHO < 1e-20:
        break
    Q = Z + RHO / OLD * Q
assert abs(balance(U) - RHS).max() < 1e-7 and 0 < U.min() and U.max() < 1

XS = [0.0] + [(i + 0.5) / N for i in range(N)] + [1.0]
FULLU = np.pad(U, 1, mode="edge")
FULLU[:, 0], FULLU[:, -1] = 0.0, 1.0


def level(c):
    """The level lines u = c as lists of points, from the lower side to the upper side."""
    links = {}
    u = FULLU
    for j in range(N + 1):
        for i in range(N + 1):
            cut = []
            for a, b in (((j, i), (j, i + 1)), ((j, i + 1), (j + 1, i + 1)), ((j + 1, i), (j + 1, i + 1)),
                         ((j, i), (j + 1, i))):
                if (u[a] > c) != (u[b] > c):
                    cut.append((a, b))
            assert len(cut) in (0, 2), "a saddle in one cell"
            if cut:
                links.setdefault(cut[0], []).append(cut[1])
                links.setdefault(cut[1], []).append(cut[0])
    ends = [e for e, v in links.items() if len(v) == 1]
    low = [e for e in ends if e[0][0] == e[1][0] == 0]
    assert len(ends) == 2 and len(low) == 1
    chain, last = [low[0]], None
    while True:
        go = [e for e in links[chain[-1]] if e != last]
        if not go:
            break
        last = chain[-1]
        chain.append(go[0])
    assert len(chain) == len(links)
    out = []
    for a, b in chain:
        t = float((c - u[a]) / (u[b] - u[a]))
        out.append((XS[a[1]] + t * (XS[b[1]] - XS[a[1]]), XS[a[0]] + t * (XS[b[0]] - XS[a[0]])))
    return out


LINES = [level(k / 20 + 1e-7) for k in range(1, 20)]
ALT = ("Two squares. (a) A random pattern of white and shaded small squares, 16 in a row. (b) The same pattern in "
       "pale with 19 lines that go from the lower side to the upper side. The lines have corners at the edges of the "
       "grains. They lie close together in white grains and far apart in shaded ones.")


@figure("n11-edg-opening", size=(FULL * 0.95, 2.8), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c, tone in ((one, "ink!45"), (two, "ink!14")):
        c.view(-0.02, 1.02, -0.02, 1.02)
        for j, row in enumerate(GRAIN):
            i = 0
            while i < M:
                k = i
                while k < M and row[k] == row[i]:
                    k += 1
                if row[i] > 1:
                    c.polygon([(i / M, j / M), (k / M, j / M), (k / M, (j + 1) / M), (i / M, (j + 1) / M)], fill=tone,
                              color=None, layer=0)
                i = k
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.9)
    for line in LINES:
        two.path(line, color="accent", width=0.8)
