"""N20, Chapter 3, fig:arco-eilenberg. A curve, a cover by discs and the shadows of its pieces on a line.

Each disc covers one of 12 pieces of the curve. The shadow of a disc is the interval of the first coordinates of the part of the
curve in the disc. The program checks that the discs over y with y in the shadow cover the slice of the curve, and that the
line over y meets the curve in three points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PIECES = 12
Y = 2.62


def curve(t):
    return np.array([5 * t + 2.5 * math.sin(2 * math.pi * t), 2.3 * t + 0.12 * math.sin(6 * math.pi * t)])


T = np.linspace(0, 1, 2401)
P = np.array([curve(t) for t in T])
LENGTH = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
CUT = [int(np.searchsorted(LENGTH, LENGTH[-1] * k / PIECES)) for k in range(PIECES + 1)]
CUT[-1] = len(T) - 1
DISCS, SHADOWS = [], []
for a, b in zip(CUT, CUT[1:]):
    part = P[a:b + 1]
    c = (part.min(axis=0) + part.max(axis=0)) / 2
    r = 1.02 * float(np.linalg.norm(part - c, axis=1).max())
    DISCS.append((c, r))
    inside = P[np.linalg.norm(P - c, axis=1) <= r]
    SHADOWS.append((float(inside[:, 0].min()), float(inside[:, 0].max())))
SLICE = [(P[i] + P[i + 1]) / 2 for i in range(len(P) - 1) if (P[i][0] - Y) * (P[i + 1][0] - Y) < 0]
OVER = [i for i, (a, b) in enumerate(SHADOWS) if a <= Y <= b]
assert len(SLICE) == 3 and len(OVER) >= 3
for p in SLICE:
    assert any(np.linalg.norm(p - DISCS[i][0]) <= DISCS[i][1] for i in OVER)
LEVEL = []
for i, (a, b) in enumerate(SHADOWS):         # each bar goes to the first free row
    row = 0
    while any(LEVEL[j] == row and a < SHADOWS[j][1] + 0.08 and SHADOWS[j][0] < b + 0.08 for j in range(i)):
        row += 1
    LEVEL.append(row)
ALT = ("A curve in the shape of a flat letter S, covered by 12 discs. Under it is a horizontal line, and under the line are "
       "bars, one for each disc. A dashed vertical line over a point y of the line meets the curve three times. The discs that "
       "contain these points and the bars under y are shaded darker.")


@figure("n20-arco-eilenberg", size=(FULL * 0.8, 3.3), alt=ALT)
def draw(c):
    base, step = -0.75, 0.17
    low = base - 0.22 - step * max(LEVEL)
    for i, (m, r) in enumerate(DISCS):
        c.circle(m, r, color="muted", width=0.5, fill=None)
        c.region([m + r * np.array([math.cos(s), math.sin(s)]) for s in np.linspace(0, 2 * math.pi, 61)[:-1]],
                 color="accent", k=0.6 if i in OVER else 0.9)
    c.curve(P[::12], color="accent", width=1.3)
    c.path([(-0.5, base), (5.6, base)], color="ink", width=0.6)
    for i, (a, b) in enumerate(SHADOWS):
        h = base - 0.22 - step * LEVEL[i]
        c.segment((a, h), (b, h), color="accent" if i in OVER else "muted", width=2.2)
    c.segment((Y, low - 0.12), (Y, 2.75), color="ink", width=0.7, dash="dashed")
    for p in SLICE:
        c.point(p, r=1.8)
    c.point((Y, base), r=1.8)
    c.label((Y, base), "y", pos="above right", gap=3)
    c.label(P[-1], "A", pos="right", gap=4)
    top = max(range(PIECES), key=lambda i: DISCS[i][0][0] + (0 if i < PIECES // 2 else -9))
    c.label(DISCS[top][0] + (DISCS[top][1], 0), "U_i", pos="right", gap=3)
    last = max((i for i in range(PIECES) if LEVEL[i] == 0), key=lambda i: SHADOWS[i][1])
    c.label((SHADOWS[last][1], base - 0.22), "V_i", pos="right", gap=3)
