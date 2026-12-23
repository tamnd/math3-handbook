"""G9, Chapter 8, fig:cobd-hopf. Two fibres of the Hopf map after the stereographic projection from e4.

K is the fibre z2 = 0, the unit circle, counterclockwise. K' is the fibre through a point (z1, z2) with a small z1 / z2 (here not so small, so
that the circle fits on the page). Both have the direction of increasing theta. The program checks that each point of K' has the same
Hopf image, that K' goes through the disc D of K once and upwards, and that the integral of Gauss gives the linking number 1.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

TAU = 2 * math.pi
CAM = Camera(-112, 24)
N = 600
T = TAU * np.arange(N) / N


def project(z1, z2):
    return np.array([z1.real, z1.imag, z2.real]) / (1 - z2.imag)


def fibre(z1, z2):
    return np.array([project(cmath.exp(1j * t) * z1, cmath.exp(1j * t) * z2) for t in T])


Z1, Z2 = 0.60 * cmath.exp(0.25j), 0.80 + 0j
K, L = fibre(1 + 0j, 0j), fibre(Z1, Z2)
assert np.allclose(K, np.stack([np.cos(T), np.sin(T), 0 * T], axis=1))
for x in L[::20]:                                       # back to the sphere: the point lies on the fibre
    r2 = x @ x
    w1, w2 = complex(x[0], x[1]) * 2 / (r2 + 1), complex(2 * x[2], r2 - 1) / (r2 + 1)
    assert np.allclose(abs(w1) ** 2 + abs(w2) ** 2, 1) and np.allclose(w1 * Z2, w2 * Z1)

HITS = []
for p, q in zip(L, np.roll(L, -1, axis=0)):
    if (p[2] < 0) != (q[2] < 0):
        x = p + p[2] / (p[2] - q[2]) * (q - p)
        if x[0] ** 2 + x[1] ** 2 < 1:
            HITS.append((x, 1 if q[2] > p[2] else -1))
assert [e for _, e in HITS] == [1]


def gauss(k, c):
    dk = (np.roll(k, -1, axis=0) - np.roll(k, 1, axis=0)) / 2
    dc = (np.roll(c, -1, axis=0) - np.roll(c, 1, axis=0)) / 2
    d = k[:, None, :] - c[None, :, :]
    num = np.einsum("ijk,ijk->ij", d, np.cross(dk[:, None, :], dc[None, :, :]))
    return (num / np.linalg.norm(d, axis=2) ** 3).sum() / (4 * math.pi)


assert np.allclose(gauss(K, L), 1, atol=1e-3)


def seen(p):
    """Where the line of sight from p to the eye meets the plane of D, and whether D is between."""
    u = -p[2] / CAM.eye[2]
    q = p + u * CAM.eye
    return u, math.hypot(q[0], q[1])


def runs(flag):
    start = next(i for i in range(N) if flag[i] != flag[i - 1])
    out = []
    for j in range(N):
        i = (start + j) % N
        if out and flag[out[-1][-1]] == flag[i]:
            out[-1].append(i)
        else:
            out.append([i])
    return [(flag[r[0]], r + [(r[-1] + 1) % N]) for r in out]


ALT = ("A shaded disc D in space whose boundary circle K is directed counterclockwise. A larger circle K prime goes through the disc once, "
       "upwards, at a marked point, and returns outside of the disc.")


@figure("g9-cobd-hopf", size=(FULL * 0.72, 2.35), alt=ALT)
def hopf(a):
    a.camera = CAM
    hidden = [seen(p)[0] > 0 and seen(p)[1] < 1 for p in L]
    parts = runs(hidden)
    for h, idx in parts:
        if h:
            a.path(L[idx[::4] + [idx[-1]]], color="series2", width=0.9, dash="dashed")
    a.path(K[::5], color=None, closed=True, fill="series1", opacity=0.22)
    for h, idx in parts:
        if not h:
            a.path(L[idx[::2] + [idx[-1]]], color="series2", width=1.4)
    front = CAM.project(L[[i for i in range(N) if seen(L[i])[0] < 0]])
    keep = [np.hypot(*(front - q).T).min() > 0.07 for q in CAM.project(K)]     # a gap in K where K' passes in front of it
    assert not all(keep)
    for k, idx in runs(keep):
        if k:
            a.path(K[idx[:-1:4] + [idx[-2]]], color="series1", width=1.4)
    k = N * 86 // 100
    a.path(K[k - 12:k + 1:4], color="series1", width=1.4, arrow="->")
    k = min((i for i in range(N) if L[i][2] > 0.9), key=lambda i: abs(L[i][2] - 0.9))
    a.path(L[[(k + j) % N for j in (-12, -8, -4, 0)]], color="series2", width=1.4, arrow="->")
    a.point(HITS[0][0], r=2.0)
    k = min(range(N), key=lambda i: CAM.project(K[i])[0])
    a.label(K[k], "K", pos="left", color="series1", gap=5)
    a.label((-0.45, -0.35, 0), "D", pos="center", color="series1")
    k = max(range(N), key=lambda i: CAM.project(L[i])[0])
    a.label(L[k], "K'", pos="right", color="series2", gap=5)
