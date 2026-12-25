"""N10, Chapter 3, fig:stm-opening. The unstable manifold of the saddle p+ of the Henon map, and its crossings with
the stable manifold near p+.

H(x, y) = (1 - 1.4 x^2 + y, 0.3 x) has the saddle p+ = (0.6314, 0.1894) with the eigenvalues -1.9237 and 0.1559.
Both branches of W^u(p+) are computed by alg:stm-unstable: the fundamental segment from a = p+ + s0 v to H^2(a),
s0 = +-1e-4, is pushed forward by H^2 ten times, and each piece is bisected in its parameter until consecutive points
are less than h = 0.002 apart (the Go package examples/N10/manifold does the same). A piece of the stable manifold is
computed in the same way with H^{-1}, whose eigenvalue 1 / 0.1559 is positive. The program checks the invariance of
the computed curve under H^2 (within 0.012 of its points), that 2000 points of the attractor lie within 0.012 of it, and that the stable piece
crosses the unstable manifold at several points other than p+ inside the window of panel (b).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

A, B = 1.4, 0.3
X = (-(1 - B) + math.sqrt((1 - B) ** 2 + 4 * A)) / (2 * A)
P = np.array([X, B * X])


def H(z):
    return np.array([1 - A * z[0] ** 2 + z[1], B * z[0]])


def Hinv(z):
    x = z[1] / B
    return np.array([x, z[0] - 1 + A * x * x])


D = np.array([[-2 * A * X, 1.0], [B, 0.0]])
EV, VEC = np.linalg.eig(D)
iu, is_ = (0, 1) if abs(EV[0]) > 1 else (1, 0)
MU, MS = EV[iu].real, EV[is_].real
assert round(MU, 4) == -1.9237 and round(MS, 4) == 0.1559
VU, VS = VEC[:, iu].real, VEC[:, is_].real


def branch(g, v, s0, h, pieces, keep=lambda z: True):
    """alg:stm-unstable: the pieces g^k of the fundamental segment from p + s0 v to g(p + s0 v)."""
    a = P + s0 * v
    b = g(a)

    def it(t, k):
        z = a + t * (b - a)
        for _ in range(k):
            z = g(z)
        return z

    curve = [a]
    for k in range(pieces):
        stack = [(0.0, 1.0, it(0.0, k), it(1.0, k), 0)]
        while stack:
            t0, t1, z0, z1, d = stack.pop()
            if np.linalg.norm(z1 - z0) > h and d < 30 and (keep(z0) or keep(z1)):
                tm = (t0 + t1) / 2
                zm = it(tm, k)
                stack += [(tm, t1, zm, z1, d + 1), (t0, tm, z0, zm, d + 1)]
                continue
            curve.append(z1)
    return np.array(curve)


H2 = lambda z: H(H(z))
U1 = branch(H2, VU, 1e-4, 0.002, 10)
U2 = branch(H2, VU, -1e-4, 0.002, 10)
U = np.vstack([U1, U2])


def dist(z, C):
    return float(np.min(np.hypot(C[:, 0] - z[0], C[:, 1] - z[1])))


# invariance: H^2 of points of the first half of each branch lies on the computed curve
WORST = []
for C in (U1, U2):
    for z in C[: len(C) // 2 : 50]:
        WORST.append(dist(H2(z), U))
assert max(WORST) < 0.012

# the attractor: 2000 points after 1000 steps from (0, 0)
z = np.zeros(2)
for _ in range(1000):
    z = H(z)
ATT = []
for _ in range(2000):
    z = H(z)
    ATT.append(z)
ATT = np.array(ATT)
assert max(dist(q, U) for q in ATT) < 0.012

# panel (b): the window about p+, and a piece of the stable manifold through it
WX, WY = (0.35, 0.95), (0.06, 0.32)


def inwin(z):
    return WX[0] - 0.1 <= z[0] <= WX[1] + 0.1 and WY[0] - 0.1 <= z[1] <= WY[1] + 0.1


S1 = branch(Hinv, VS, 1e-4, 0.001, 4, inwin)
S2 = branch(Hinv, VS, -1e-4, 0.001, 4, inwin)
S = np.vstack([S1[::-1], [P], S2])
S = S[[inwin(z) for z in S]]
# the stable curve near p+ is nearly straight: it stays within 0.02 of the stable line inside the window
n = np.array([-VS[1], VS[0]]) / np.linalg.norm(VS)
assert max(abs(float(np.dot(z - P, n))) for z in S) < 0.02


def crossings(C1, C2):
    """Intersection points of two polylines (proper crossings of their segments)."""
    out = []
    for i in range(len(C1) - 1):
        p, r = C1[i], C1[i + 1] - C1[i]
        q = C2[:-1]
        s = C2[1:] - C2[:-1]
        den = r[0] * s[:, 1] - r[1] * s[:, 0]
        ok = np.abs(den) > 1e-15
        qp = q - p
        t = np.where(ok, (qp[:, 0] * s[:, 1] - qp[:, 1] * s[:, 0]) / np.where(ok, den, 1), -1)
        u = np.where(ok, (qp[:, 0] * r[1] - qp[:, 1] * r[0]) / np.where(ok, den, 1), -1)
        for j in np.nonzero(ok & (t >= 0) & (t < 1) & (u >= 0) & (u < 1))[0]:
            out.append(p + t[j] * r)
    return out


def win(z):
    return WX[0] <= z[0] <= WX[1] and WY[0] <= z[1] <= WY[1]


UW = [U1[[inwin(z) for z in U1]], U2[[inwin(z) for z in U2]]]
HOM = [c for C in UW for c in crossings(S, C) if win(c) and np.linalg.norm(c - P) > 1e-3]
assert len(HOM) >= 4


def thin(C, d):
    """Drop the points closer than d to the last kept one."""
    out, last = [], None
    for z in np.asarray(C):
        if last is None or np.linalg.norm(z - last) >= d:
            out.append(tuple(z))
            last = z
    return out


def pieces(C, ok):
    """Runs of consecutive points of C that satisfy ok."""
    out, cur = [], []
    for z in C:
        if ok(z):
            cur.append(tuple(z))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [c for c in out if len(c) > 1]


ALT = ("Two panels. Left: an accent curve shaped like a folded boomerang, with grey dots of the Hénon attractor "
       "lying on its strands; the curve is the unstable manifold of the saddle. Right: a close view near the "
       "saddle, where several nearly parallel accent strands of the unstable manifold are crossed by a dashed steep "
       "curve, the stable manifold; dots mark the crossings.")


@figure("n10-stm-opening", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(-1.4, 1.4, -0.45, 0.45, xticks=[-1, 1], yticks=[-0.4, 0.4], zero="", over=0.1)
    for C in (U1, U2):
        for piece in pieces(C, lambda z: abs(z[0]) <= 1.4 and abs(z[1]) <= 0.45):
            a.path(thin(piece, 0.015), color="accent", width=style.VECTOR)
    for q in ATT[:400]:
        a.point(tuple(q), r=0.6, color="muted")
    a.point(tuple(P), r=1.6, label="p_+", pos="above right")
    a.caption = r"$W^u(p_+)$ and the attractor"
    b.view(WX[0], WX[1] + 0.05, WY[0], WY[1] + 0.045)
    b.axes(WX[0], WX[1], WY[0], WY[1], xticks=[0.4, 0.9], yticks=[0.1, 0.3], zero="", origin=(WX[0], WY[0]), over=0.03)
    for C in UW:
        for piece in pieces(C, win):
            b.path(thin(piece, 0.004), color="accent", width=style.VECTOR)
    b.path(thin(S, 0.004), color="ink", width=style.VECTOR, dash="dashed")
    for c in HOM:
        b.point(tuple(c), r=1.2)
    b.point(tuple(P), r=1.6)
    b.label(tuple(P), "p_+", pos="above right", gap=6)
    b.caption = r"near $p_+$"
