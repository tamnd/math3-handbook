"""A8, Chapter 9, fig:ytab-limit-shape. The shape of a random permutation of 1000 numbers against the limit curve.

The program shuffles 1, ..., 1000 with a fixed seed and runs Robinson-Schensted row insertion to get the shape lambda of
the tableau P. It checks that lambda is a partition of 1000 and that its first row is as long as the longest
increasing subsequence, found by patience sorting. It turns the diagram as in the text, with u = (x - y)/sqrt(n) and
v = (x + y)/sqrt(n), and checks that the region between the edge and v = |u| has the area 2, the area under Omega - |u|.
It checks that the edge stays within 0.15 of Omega.
"""

import bisect
import math
import random

import numpy as np

from mhb.figlib import FULL, figure

N = 1000
RNG = random.Random(2026)
PERM = list(range(1, N + 1))
RNG.shuffle(PERM)

ROWS = []
for a in PERM:
    x = a
    for r in ROWS:
        k = bisect.bisect_right(r, x)
        if k == len(r):
            r.append(x)
            x = None
            break
        r[k], x = x, r[k]
    if x is not None:
        ROWS.append([x])
LAM = [len(r) for r in ROWS]
assert sum(LAM) == N and all(p >= q for p, q in zip(LAM, LAM[1:]))
TAILS = []
for a in PERM:
    k = bisect.bisect_left(TAILS, a)
    if k == len(TAILS):
        TAILS.append(a)
    else:
        TAILS[k] = a
assert LAM[0] == len(TAILS)

PTS = [(0, len(LAM))]
for i in range(len(LAM) - 1, -1, -1):
    for p in ((LAM[i], i + 1), (LAM[i], i)):
        if p != PTS[-1]:
            PTS.append(p)
S = math.sqrt(N)
U = np.array([(x - y) / S for x, y in PTS])
V = np.array([(x + y) / S for x, y in PTS])
assert np.all(np.diff(U) > 0)


def omega(u):
    u = np.asarray(u, dtype=float)
    out = np.abs(u)
    m = np.abs(u) <= 2
    out[m] = 2 / np.pi * (u[m] * np.arcsin(u[m] / 2) + np.sqrt(4 - u[m] ** 2))
    return out


GRID = np.linspace(-2, 2, 4001)
assert abs(np.sum((omega(GRID) - np.abs(GRID))[:-1] + (omega(GRID) - np.abs(GRID))[1:]) / 2 * (GRID[1] - GRID[0])
           - 2) < 1e-3
AREA = float(np.sum(((V - np.abs(U))[:-1] + (V - np.abs(U))[1:]) / 2 * np.diff(U)))
assert abs(AREA - 2) < 1e-9
SAMPLE = np.linspace(U[0], U[-1], 4000)
assert np.max(np.abs(np.interp(SAMPLE, U, V) - omega(SAMPLE))) < 0.15

ALT = ("Axes u from -2.5 to 2.5 and v from 0 to 2.5. Two thin lines v = |u| form a V. Inside it, a fine staircase, "
       "the edge of the turned and shrunk diagram of a random permutation of 1000 numbers, runs from about u = -1.8 "
       "to u = 1.8. A smooth curve, the limit shape Omega, leaves the V at u = -2 and u = 2 and dips to the height 4 "
       "over pi, about 1.27, at u = 0. It stays close to the staircase.")


@figure("a8-ytab-limit-shape", size=(FULL, 2.6), alt=ALT)
def limit_shape(c):
    c.axes(-2.6, 2.6, 0, 2.6, xlabel="u", ylabel="v", xticks=[-2, -1, 1, 2], yticks=[1, 2])
    c.segment((-2.5, 2.5), (0, 0), color="muted", width=0.5)
    c.segment((0, 0), (2.5, 2.5), color="muted", width=0.5)
    c.function(lambda u: float(omega([u])[0]), -2.5, 2.5, n=400, color="accent")
    c.polyline(list(zip(U, V)), color="ink", width=0.5)
    c.label((1.3, float(omega([1.3])[0]) + 0.1), r"\Omega", pos="above right", color="accent", size="small")
