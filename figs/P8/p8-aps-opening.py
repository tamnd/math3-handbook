"""P8, Chapter 11, fig:aps-opening. The covariance matrix of a Gaussian vector in the plane and of three samples.

The matrix S = (2.2, 1.1; 1.1, 1.0) is the covariance matrix of a Gaussian vector with the mean 0. For N = 5, 20 and 200
the program takes the first N points of one sample with a fixed seed. It draws the ellipse <x, S^-1 x> = 4 and the same
ellipse for the mean of the matrices x x^T of the points. It checks that the error of the matrix falls with N.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S = np.array([[2.2, 1.1], [1.1, 1.0]])
W, H = 4.6, 3.4
POINTS = np.random.default_rng(4).standard_normal((200, 2)) @ np.linalg.cholesky(S).T


def ellipse(s):
    w, v = np.linalg.eigh(s)
    root = v @ np.diag(np.sqrt(w)) @ v.T
    pts = [2 * root @ (math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 121)]
    inverse = np.linalg.inv(s)
    assert all(math.isclose(p @ inverse @ p, 4, rel_tol=1e-9) for p in pts)
    assert all(abs(p[0]) < W and abs(p[1]) < H for p in pts)
    return [(float(p[0]), float(p[1])) for p in pts]


SAMPLES = {n: POINTS[:n].T @ POINTS[:n] / n for n in (5, 20, 200)}
ERROR = [float(np.linalg.norm(m - S, 2)) for m in SAMPLES.values()]
print("errors", ERROR)
assert ERROR[0] > ERROR[1] > ERROR[2]

ALT = ("Three panels with dots, a dashed ellipse that rises to the right, and a solid ellipse. (a) With five dots the "
       "solid ellipse has a different size or direction. (b) With 20 dots the two are closer. (c) With 200 dots they "
       "nearly agree.")


@figure("p8-aps-opening", size=(0.9 * FULL, 1.5), panels=3, alt=ALT)
def opening(a, b, c):
    for p, n in ((a, 5), (b, 20), (c, 200)):
        p.view(-W, W, -H, H)
        p.scatter([(float(x), float(y)) for x, y in POINTS[:n] if abs(x) < W and abs(y) < H], color="ink",
                  r=1.3 if n < 100 else 0.8)
        p.curve(ellipse(S), color="ink", width=0.8, dash="dashed")
        p.curve(ellipse(SAMPLES[n]), color="accent", width=1.1)
        p.caption = f"$N = {n}$"
