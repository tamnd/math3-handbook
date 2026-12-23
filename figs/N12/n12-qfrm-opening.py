"""N12, Chapter 6, fig:qfrm-opening. The L-shape with the level lines of its first Dirichlet eigenfunction.

The L-shape is (-1, 1)^2 minus [0, 1] x [-1, 0]. The program solves the five-point difference problem on the mesh of
width 1/24 (dense symmetric eigensolver), checks that the first eigenvalue is within 1 percent of the value
9.6397238440 of Fox, Henrici and Moler and that the eigenvector has one sign, and draws the level lines of the
eigenvector at 0.1, ..., 0.9 times its maximum by marching squares.
"""

import numpy as np

from mhb.figlib import FULL, figure

M = 24                      # mesh points per unit length
N = 2 * M                   # mesh points 0..N in each direction
H = 1.0 / M
LAMBDA = 9.6397238440


def inside(i, j):
    return 0 < i < N and 0 < j < N and not (i >= M and j <= M)


IDX = {}
for j in range(N + 1):
    for i in range(N + 1):
        if inside(i, j):
            IDX[(i, j)] = len(IDX)
A = np.zeros((len(IDX), len(IDX)))
for (i, j), p in IDX.items():
    A[p, p] = 4 / H**2
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        q = IDX.get((i + d[0], j + d[1]))
        if q is not None:
            A[p, q] = -1 / H**2
EV, VEC = np.linalg.eigh(A)
assert abs(EV[0] - LAMBDA) < 0.01 * LAMBDA, EV[0]
v = VEC[:, 0] * np.sign(VEC[:, 0].sum())
assert v.min() > 0
F = np.zeros((N + 1, N + 1))          # F[j, i] at (x, y) = (-1 + i H, -1 + j H)
for (i, j), p in IDX.items():
    F[j, i] = v[p] / v.max()
XS = -1 + H * np.arange(N + 1)
LEVELS = [0.1 * k for k in range(1, 10)]


def march(f, xs, ys, c):
    """The segments of the level line f = c, by marching squares on the grid f[j, i] at (xs[i], ys[j])."""
    segs = []
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            corners = [(xs[i], ys[j], f[j, i]), (xs[i + 1], ys[j], f[j, i + 1]),
                       (xs[i + 1], ys[j + 1], f[j + 1, i + 1]), (xs[i], ys[j + 1], f[j + 1, i])]
            pts = []
            for a in range(4):
                x0, y0, f0 = corners[a]
                x1, y1, f1 = corners[(a + 1) % 4]
                if (f0 - c) * (f1 - c) < 0:
                    t = (c - f0) / (f1 - f0)
                    pts.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
            if len(pts) == 2:
                segs.append(pts)
            elif len(pts) == 4:
                segs.append(pts[0:2])
                segs.append(pts[2:4])
    return segs


def chain(segs):
    """Join segments with common ends into polylines."""
    key = lambda p: (round(p[0], 9), round(p[1], 9))
    ends = {}
    for k, s in enumerate(segs):
        for e in (0, 1):
            ends.setdefault(key(s[e]), []).append((k, e))
    used = [False] * len(segs)
    lines = []
    for k in range(len(segs)):
        if used[k]:
            continue
        used[k] = True
        line = [segs[k][0], segs[k][1]]
        for front in (False, True):
            while True:
                p = line[0] if front else line[-1]
                nxt = None
                for (m, e) in ends.get(key(p), []):
                    if not used[m]:
                        nxt = (m, e)
                        break
                if nxt is None:
                    break
                m, e = nxt
                used[m] = True
                q = segs[m][1 - e]
                if front:
                    line.insert(0, q)
                else:
                    line.append(q)
        lines.append(line)
    return lines


ALT = ("An L-shaped region made of three unit squares: the square from -1 to 1 in both directions without its lower "
       "right quarter. Nine closed level lines of the first eigenfunction fill it. The outer ones follow the edge, "
       "bending around the inner corner at the origin; the inner ones are small ovals in the upper left square, where "
       "the eigenfunction is largest.")

OUTLINE = [(-1, -1), (0, -1), (0, 0), (1, 0), (1, 1), (-1, 1)]


@figure("n12-qfrm-opening", size=(FULL * 0.55, 2.9), alt=ALT)
def opening(c):
    c.region(OUTLINE, color="accent", k=0.93)
    c.polygon(OUTLINE, color="ink", width=1.0)
    for lev in LEVELS:
        for line in chain(march(F, XS, XS, lev)):
            c.path(line, color="accent", width=0.7)
    c.point((0, 0), color="ink", r=1.4)
    c.label((0, 0), r"\text{corner}", pos="below right", size="scriptsize")
    c.label((0.5, -0.5), r"\lambda_1 \approx 9.6397", pos="center", size="small")
