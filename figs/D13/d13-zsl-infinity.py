"""D13, Chapter 13, fig:zsl-infinity. The central arrangement of the five planes a_k . x = 0 in R^3 with normals
a_1 = e_1, a_2 = e_2, a_3 = e_3, a_4 = (1, 1, 1), a_5 = (1, 2, 0). Its matroid has beta = 2. (a) The traces of the
other four planes on the plane x_3 = 1 (H_3 sent to infinity). (b) The traces on the plane x_1 + 2 x_2 = 1 (H_5
sent to infinity). The two pictures differ (three lines through one point in (a), two parallel lines in (b)), but
each has exactly 2 bounded regions (shaded). Checked below: beta is computed from the rank function, the lines are
computed in an orthonormal frame of each plane, the bounded regions are counted on a grid of a window that holds
every crossing with a margin, and there are 2 of them each time."""

import math
from itertools import combinations

import numpy as np

from mhb.figlib import figure

A = [np.array(v, dtype=float) for v in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 0)]]


def rank(S):
    return int(np.linalg.matrix_rank(np.array([A[i] for i in S]))) if S else 0


BETA = (-1) ** 2 * sum((-1) ** k * (3 - rank(S)) for k in range(6) for S in combinations(range(5), k))
assert BETA == 2


def frame(a):
    """An orthonormal basis u, v of the plane a . x = 0, and the point p0 of a . x = 1 nearest 0."""
    t = np.array([0.0, 0.0, 1.0]) if abs(a[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    u = np.cross(a, t)
    u /= np.linalg.norm(u)
    v = np.cross(a, u)
    v /= np.linalg.norm(v)
    return a / (a @ a), u, v


def decone(h):
    p0, u, v = frame(A[h])
    return [(np.array([A[k] @ u, A[k] @ v]), float(-(A[k] @ p0))) for k in range(5) if k != h]


def crossings(lines):
    out = []
    for (n1, c1), (n2, c2) in combinations(lines, 2):
        M = np.array([n1, n2])
        if abs(np.linalg.det(M)) > 1e-9:
            out.append(np.linalg.solve(M, [c1, c2]))
    return out


def clip(poly, n, c, keep):
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = keep * (n @ p - c), keep * (n @ q - c)
        if fp >= 0:
            out.append(p)
        if fp * fq < 0:
            out.append(p + fp / (fp - fq) * (q - p))
    return out


PANELS = []
for h in (2, 4):
    L = decone(h)
    P = crossings(L)
    ctr = (np.min(P, axis=0) + np.max(P, axis=0)) / 2 + np.array([0.013, 0.007])   # no line through a corner
    half = 0.5 * float(np.max(np.max(P, axis=0) - np.min(P, axis=0))) + 0.7
    box = (ctr[0] - half, ctr[0] + half, ctr[1] - half, ctr[1] + half)
    gx = np.linspace(box[0], box[1], 700) + 1e-4
    gy = np.linspace(box[2], box[3], 700) + 2e-4
    X, Y = np.meshgrid(gx, gy)
    code = np.zeros(X.shape, dtype=np.int64)
    for k, (n, c) in enumerate(L):
        code |= ((n[0] * X + n[1] * Y > c).astype(np.int64) << k)
    edge = set(np.unique(code[0])) | set(np.unique(code[-1])) | set(np.unique(code[:, 0])) | set(np.unique(code[:, -1]))
    inner = [cd for cd in np.unique(code) if cd not in edge]
    assert len(inner) == BETA
    square = [np.array([box[0], box[2]]), np.array([box[1], box[2]]), np.array([box[1], box[3]]),
              np.array([box[0], box[3]])]
    shade = []
    for cd in inner:
        poly = square
        for k, (n, c) in enumerate(L):
            poly = clip(poly, n, c, 1 if (cd >> k) & 1 else -1)
        shade.append(poly)
    segs = []
    for n, c in L:
        poly = square
        pts = []
        for i in range(4):                       # where the line meets the sides of the window
            p, q = square[i], square[(i + 1) % 4]
            fp, fq = n @ p - c, n @ q - c
            if fp * fq < 0:
                pts.append(p + fp / (fp - fq) * (q - p))
        assert len(pts) == 2
        segs.append(pts)
    PANELS.append((shade, segs, ctr))
assert len(crossings(decone(2))) == 6 and len(crossings(decone(4))) == 5   # a triple point, a parallel pair

ALT = ("Two square windows, each crossed by four lines. Left: three lines through one point and a fourth line that "
       "cuts them; two small triangles are shaded. Right: two parallel lines and two other lines; two bounded "
       "pieces are shaded. Each window shows exactly two bounded regions.")


@figure("d13-zsl-infinity", size=(4.2, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def infinity(a, b):
    for cv, (shade, segs, ctr) in zip((a, b), PANELS):
        for poly in shade:
            cv.region([tuple(p) for p in poly])
        for p, q in segs:
            cv.segment(tuple(p), tuple(q), width=1.0)
    a.caption = r"$x_3 = 1$"
    b.caption = r"$x_1 + 2x_2 = 1$"
