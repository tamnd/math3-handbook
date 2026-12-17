"""Shared computation for fig:stm-homoclinic and fig:stm-tangle: the time-2 pi map of the forced pendulum.

The map P sends (theta, v) at t = 0 to the solution of theta' = v, v' = -sin theta + 0.2 cos t at t = 2 pi (RK4, 400
steps); Pinv integrates back to t = -2 pi. The saddle is found by Newton's method, and the branches of its manifolds
by pushing a fundamental segment forward (alg:stm-unstable), refined until consecutive points inside a window are
within h.
"""

import math

import numpy as np

EPS, NS = 0.2, 400


def flow(z, t0, t1, n=NS):
    z = np.array(z, float)
    h, t = (t1 - t0) / n, t0

    def F(t, z):
        return np.stack([z[..., 1], -np.sin(z[..., 0]) + EPS * math.cos(t)], axis=-1)

    for _ in range(n):
        k1 = F(t, z)
        k2 = F(t + h / 2, z + h / 2 * k1)
        k3 = F(t + h / 2, z + h / 2 * k2)
        k4 = F(t + h, z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
    return z


def P(z):
    return flow(z, 0, 2 * math.pi)


def Pinv(z):
    return flow(z, 0, -2 * math.pi)


def jac(g, z, h=1e-6):
    return np.column_stack([(g(z + h * e) - g(z - h * e)) / (2 * h) for e in np.eye(2)])


SAD = np.array([math.pi - 0.1, 0.0])
for _ in range(8):
    SAD = SAD - np.linalg.solve(jac(P, SAD, 1e-7) - np.eye(2), P(SAD) - SAD)
EV, VEC = np.linalg.eig(jac(P, SAD))
IU = 0 if abs(EV[0]) > 1 else 1
MU, MS = EV[IU].real, EV[1 - IU].real
VU, VS = VEC[:, IU].real, VEC[:, 1 - IU].real
VU, VS = VU * np.sign(VU[1]), VS * np.sign(VS[1])
SHIFT = np.array([2 * math.pi, 0.0])
PR, PL = SAD, SAD - SHIFT


def branch(g, base, v, mu, pieces, h, keep, s0=1e-5, maxn=400000, last=1.0):
    """g^k of the fundamental segment from base + s0 v to base + mu s0 v, for k < pieces, as one polyline. The
    last piece is the image of the part from base + s0 v to base + mu^last s0 v only."""
    out = []
    for k in range(pieces):
        t = np.linspace(0, last if k == pieces - 1 else 1, 200)
        while True:
            img = base + (s0 * mu ** t)[:, None] * v
            for _ in range(k):
                img = g(img)
            d = np.hypot(*np.diff(img, axis=0).T)
            ok = np.array([keep(p) for p in img])
            bad = (d > h) & (ok[:-1] | ok[1:])
            if not bad.any() or len(t) > maxn:
                break
            t = np.sort(np.concatenate([t, (t[:-1][bad] + t[1:][bad]) / 2]))
        out.append(img if k == 0 else img[1:])
    return np.vstack(out)


def crossings(C1, C2):
    """(i, j, point) for the proper crossings of the segments i of C1 and j of C2."""
    out = []
    q, s = C2[:-1], C2[1:] - C2[:-1]
    for i in range(len(C1) - 1):
        p, r = C1[i], C1[i + 1] - C1[i]
        den = r[0] * s[:, 1] - r[1] * s[:, 0]
        ok = np.abs(den) > 1e-15
        qp = q - p
        t = np.where(ok, (qp[:, 0] * s[:, 1] - qp[:, 1] * s[:, 0]) / np.where(ok, den, 1), -1)
        u = np.where(ok, (qp[:, 0] * r[1] - qp[:, 1] * r[0]) / np.where(ok, den, 1), -1)
        for j in np.nonzero(ok & (t >= 0) & (t < 1) & (u >= 0) & (u < 1))[0]:
            out.append((i, int(j), p + t[j] * r))
    return out


def angle(C1, i, C2, j):
    """The angle between the segments i of C1 and j of C2, in (0, pi/2]."""
    a, b = C1[i + 1] - C1[i], C2[j + 1] - C2[j]
    c = abs(float(np.dot(a, b))) / (np.linalg.norm(a) * np.linalg.norm(b))
    return math.acos(min(1.0, c))
