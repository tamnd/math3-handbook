"""G26, Chapter 9, fig:jhne-khachiyan. Khachiyan's method for the four points (0,0), (4,0), (5,3), (1,2).

The weights start at 1/4. A step finds the largest rho_j = q_j^T X^{-1} q_j with q_j = (p_j, 1) and moves the weight
beta = (rho / 3 - 1) / (rho - 1) to the point p_j. The ellipse E = {(x - c)^T S^{-1} (x - c) <= rho - 1} contains the
points and has the area pi (rho - 1) sqrt(det S). The Löwner ellipse is computed apart from the method: it is the
conic of least area in the pencil of conics through the four points. The program checks the areas of the table of
Section 9.7.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([[0.0, 0.0], [4.0, 0.0], [5.0, 3.0], [1.0, 2.0]])
Q = np.hstack([P, np.ones((4, 1))])


def state(a):
    X = (Q.T * a) @ Q
    rho = np.einsum("ij,jk,ik->i", Q, np.linalg.inv(X), Q)
    c = a @ P
    S = ((P - c).T * a) @ (P - c)
    return rho, c, S


def ellipse_of(a, n=300):
    rho, c, S = state(a)
    r = rho.max()
    w, V = np.linalg.eigh(S * (r - 1))
    t = np.linspace(0, 2 * math.pi, n)
    pts = c + (np.stack([np.cos(t), np.sin(t)], axis=1) * np.sqrt(w)) @ V.T
    return pts, math.pi * (r - 1) * math.sqrt(np.linalg.det(S))


def step(a):
    rho, _, _ = state(a)
    j, r = int(np.argmax(rho)), rho.max()
    beta = (r / 3 - 1) / (r - 1)
    a = (1 - beta) * a
    a[j] += beta
    return a


alphas = [np.full(4, 0.25)]
for _ in range(8):
    alphas.append(step(alphas[-1]))
ELL = {k: ellipse_of(alphas[k]) for k in (0, 1, 2, 8)}
assert np.allclose([ELL[k][1] for k in (0, 1, 2, 8)], [18.9460, 19.4752, 17.1482, 16.1289], atol=1e-3)
for k in (0, 2, 8):
    rho, c, S = state(alphas[k])
    assert np.all(np.einsum("ij,jk,ik->i", P - c, np.linalg.inv(S), P - c) <= rho.max() - 1 + 1e-9)


# the Löwner ellipse: the pencil of conics through the four points, from two pairs of lines
def line(p, q):
    return np.cross(np.append(p, 1), np.append(q, 1))


def pair(l1, l2):
    M = np.outer(l1, l2)
    return (M + M.T) / 2


C1 = pair(line(P[0], P[1]), line(P[2], P[3]))
C2 = pair(line(P[1], P[2]), line(P[3], P[0]))


def area(lam):
    M = lam * C1 + (1 - lam) * C2
    A = M[:2, :2]
    if np.linalg.det(A) <= 0:
        return math.inf
    return math.pi * abs(np.linalg.det(M)) / np.linalg.det(A) ** 1.5


lams = np.linspace(-1, 2, 30001)
vals = np.array([area(x) for x in lams])
i = int(np.argmin(vals))
lo, hi = lams[max(i - 1, 0)], lams[min(i + 1, len(lams) - 1)]
for _ in range(100):
    m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
    lo, hi = (lo, m2) if area(m1) < area(m2) else (m1, hi)
LAM = (lo + hi) / 2
assert np.allclose(area(LAM), 15.5952, atol=1e-3)
M = LAM * C1 + (1 - LAM) * C2
A, b = M[:2, :2], M[:2, 2]
CL = -np.linalg.solve(A, b)
K = CL @ A @ CL - M[2, 2]
w, V = np.linalg.eigh(A / K)
assert np.all(w > 0)
t = np.linspace(0, 2 * math.pi, 300)
LOW = CL + (np.stack([np.cos(t), np.sin(t)], axis=1) / np.sqrt(w)) @ V.T
assert np.allclose(np.einsum("ij,jk,ik->i", P - CL, A / K, P - CL), 1)       # through all four points
assert 1 < ELL[8][1] / area(LAM) < 1.0353

ALT = ("Four points in the plane with the corners (0, 0), (4, 0), (5, 3) and (1, 2) of their convex hull. Around "
       "them lie four ellipses: the dashed ellipse after 0 steps, the ellipse after 2 steps, the ellipse after 8 "
       "steps, and the thick Löwner ellipse that passes through all four points. The ellipses are not nested: they "
       "cross each other, and on the right, near the side from (4, 0) to (5, 3), the later ellipses reach out "
       "beyond the dashed one.")


def top_point(pts, d):
    return pts[int(np.argmax(pts @ np.asarray(d)))]


@figure("g26-jhne-khachiyan", size=(FULL, 3.0), alt=ALT)
def khachiyan(c):
    c.polygon(P[[0, 1, 2, 3]], color="muted", width=0.5)
    c.curve(ELL[0][0], color="muted", width=0.7, dash="dashed")
    c.curve(ELL[2][0], color="muted", width=0.7)
    c.curve(ELL[8][0], color="ink", width=0.6)
    c.curve(LOW, color="accent", width=1.4)
    for k, d, at in ((0, (-0.45, 0.9), (-0.7, 3.2)), (2, (-0.65, 0.76), (-0.7, 2.75)), (8, (-0.8, 0.6), (-0.7, 2.3))):
        q = top_point(ELL[k][0], d)
        c.segment(at, q, color="muted", width=0.3)
        c.label(at, str(k), pos="left", size="footnotesize")
    q = top_point(LOW, (1, 0.3))
    at = np.array([6.25, q[1]])
    c.segment(at, q, color="muted", width=0.3)
    c.label(at, "\\mathcal{L}", pos="right", color="accent")
    for p, pos in zip(P, ("above right", "above left", "center", "below right")):
        c.point(p)
        at = p + np.array([-0.5, -0.35]) if pos == "center" else p      # (5,3): inside the corner, off both sides
        if not p.any():      # (0,0): off the side to (1,2)
            at = p + np.array([0.18, 0.0])
        c.label(at, "(%d,%d)" % tuple(p), pos=pos)
