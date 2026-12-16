"""G3, Chapter 6, fig:gcv-convergence.

The largest error of the discrete curvatures on meshes of the torus with A = 2 and R = 0.8, against the number n of
grid steps around the torus (with n/2 steps around the tube), on logarithmic scales. The vertices are the points u =
2 pi i/n, v = 2 pi j/(n/2), and each grid square is cut into two triangles. Filled dots: all diagonals run the same
way (six triangles at each vertex). Hollow dots: the diagonals alternate like a chessboard (four or eight triangles
at each vertex). Solid lines: the error of D_i / A_i against K; dashed lines: the error of <L_i, N_i> / (2 A_i)
against H, with the barycentric area A_i, the angle defect D_i and the cotangent vector L_i of alg:gcv-discrete. On
the regular meshes both errors fall by a factor near 4 when n doubles from 16 on; on the alternating meshes they stay
near 0.52 and 0.4.

The method: the program computes the three quantities at every vertex as the Go package examples/G3/mesh does, and
compares them with K = cos v / (R (A + R cos v)) and H = -(A + 2 R cos v) / (2 R (A + R cos v)). The test
TestTorusConvergence of that package prints the same numbers.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, R = 2.0, 0.8
NS = [8, 16, 32, 64, 128]


def mesh(n, m, alternate):
    i, j = np.meshgrid(np.arange(n), np.arange(m), indexing="ij")
    u, v = 2 * np.pi * i / n, 2 * np.pi * j / m
    V = np.stack([(A + R * np.cos(v)) * np.cos(u), (A + R * np.cos(v)) * np.sin(u), R * np.sin(v)], -1).reshape(-1, 3)
    p, q = i * m + j, ((i + 1) % n) * m + j
    w, z = ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m
    flip = ((i + j) % 2 == 1) & alternate
    t1 = np.where(flip[..., None], np.stack([p, q, z], -1), np.stack([p, q, w], -1)).reshape(-1, 3)
    t2 = np.where(flip[..., None], np.stack([q, w, z], -1), np.stack([p, w, z], -1)).reshape(-1, 3)
    return V, np.concatenate([t1, t2]), u.ravel(), v.ravel()


def errors(n, alternate):
    V, T, u, v = mesh(n, n // 2, alternate)
    N = len(V)
    area, defect, lap = np.zeros(N), np.full(N, 2 * np.pi), np.zeros((N, 3))
    X = V[T]
    a = np.linalg.norm(np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), axis=1) / 2
    for k in range(3):
        i, j, l = k, (k + 1) % 3, (k + 2) % 3
        e1, e2 = X[:, i] - X[:, l], X[:, j] - X[:, l]
        c, s = (e1 * e2).sum(1), np.linalg.norm(np.cross(e1, e2), axis=1)
        np.add.at(defect, T[:, l], -np.arctan2(s, c))
        np.add.at(area, T[:, l], a / 3)
        d = (X[:, j] - X[:, i]) * (c / s / 2)[:, None]
        np.add.at(lap, T[:, i], d)
        np.add.at(lap, T[:, j], -d)
    K = np.cos(v) / (R * (A + R * np.cos(v)))
    H = -(A + 2 * R * np.cos(v)) / (2 * R * (A + R * np.cos(v)))
    nrm = np.stack([np.cos(v) * np.cos(u), np.cos(v) * np.sin(u), np.sin(v)], -1)
    assert abs(defect.sum()) < 1e-8                         # the total defect is 0 on the torus
    return np.max(np.abs(defect / area - K)), np.max(np.abs((lap * nrm).sum(1) / (2 * area) - H))


ERR = {alt: [errors(n, alt) for n in NS] for alt in (False, True)}
for k in range(2, len(NS)):                                # from n = 16 on
    assert all(3.5 < ERR[False][k - 1][c] / ERR[False][k][c] < 4.5 for c in (0, 1))
assert abs(ERR[False][3][0] - 0.00441) < 1e-4 and abs(ERR[True][4][0] - 0.521) < 2e-3
ALT = ("A graph on logarithmic scales of the error against the number of grid steps, from 8 to 128. Two lines, "
       "solid and dashed, fall steadily by about a factor of 4 per doubling, to near one thousandth. Two other "
       "lines, also solid and dashed, stay flat near one half.")


def y(e):
    return math.log10(e)


@figure("g3-gcv-convergence", size=(FULL * 0.7, 2.4), aspect="auto", alt=ALT)
def conv(c):
    c.axes(3, 7.3, -3.6, 0.3, xlabel="n", ylabel=r"\text{error}", xticks=[3, 4, 5, 6, 7],
           xticklabels=["8", "16", "32", "64", "128"], yticks=[-3, -2, -1, 0],
           yticklabels=[r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"], origin=(3, -3.6), zero="")
    xs = [math.log2(n) for n in NS]
    for alt, col, mark in ((False, "series1", False), (True, "series2", True)):
        for k, dash in ((0, None), (1, "dashed")):
            pts = [(x, y(e[k])) for x, e in zip(xs, ERR[alt])]
            c.path(pts, color=col, width=0.8, **({"dash": dash} if dash else {}))
            for p in pts:
                c.point(p, color=col, hollow=mark)
