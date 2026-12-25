"""G6, Chapter 7, fig:ajac-opening. Two paths from p_0 to p on a torus, and their lifts to the plane.

The lattice is Z + tau Z with tau = 0.3 + 0.9i. A point s + t tau of the plane goes to the point of the ring torus with
the angles u = U0 + 2 pi s round the ring and v = V0 + 2 pi t round the tube, R = 1 and r = 0.42. The lift of p_0 is
z_0 = 0.22 + 0.3 tau. The solid path goes straight from z_0 to z_0 + d with d = 0.3 + 0.07 tau. The dashed path goes
from z_0 to z_0 + d + 1; it leaves the straight line by a sine wave in t, so that on the torus it meets the solid path
only at the two ends. The program checks this, and that no part of the two paths is behind the torus.
"""

import math

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

TAU = complex(0.3, 0.9)
R, RT = 1.0, 0.42
AZ, EL = -58, 40
CAM = Camera(AZ, EL)
S0, T0, DS, DT = 0.22, 0.3, 0.3, 0.07
U0, V0 = math.radians(-85), math.radians(-38)
WAVE = 0.075


def solid(k):
    return S0 + k * DS, T0 + k * DT


def dashed(k):
    return S0 + k * (DS + 1), T0 + k * DT - WAVE * math.sin(2 * math.pi * k)


def plane(st):
    z = st[0] + st[1] * TAU
    return (z.real, z.imag)


def ring(u, v):
    return np.array([(R + RT * math.cos(v)) * math.cos(u), (R + RT * math.cos(v)) * math.sin(u), RT * math.sin(v)])


def torus(st):
    return ring(U0 + 2 * math.pi * st[0], V0 + 2 * math.pi * st[1])


KS = np.linspace(0, 1, 241)
A = np.array([solid(k) for k in KS])
B = np.array([dashed(k) for k in KS])
for i, (s, t) in enumerate(B[1:-1]):
    d = A - (s, t)
    d -= np.round(d)
    near = np.min(np.hypot(d[:, 0], d[:, 1]))
    assert near > 0.02 or min(KS[i + 1], 1 - KS[i + 1]) < 0.09, (KS[i + 1], near)
assert np.allclose(B[-1] - A[-1], (1, 0))

NU, NV = 72, 32
US = np.linspace(0, 2 * math.pi, NU + 1)
VS = np.linspace(0, 2 * math.pi, NV + 1)
FACES = [np.array([ring(US[i], VS[j]), ring(US[i + 1], VS[j]), ring(US[i + 1], VS[j + 1]), ring(US[i], VS[j + 1])])
         for i in range(NU) for j in range(NV)]
TRI = np.array([q[[0, 1, 2]] for q in FACES] + [q[[0, 2, 3]] for q in FACES])
T2, TD = CAM.project(TRI), CAM.depth(TRI)
LIGHT = np.array([-0.4, -0.5, 1.0]) / np.linalg.norm([-0.4, -0.5, 1.0])


def hidden(p, eps=0.03):
    q, d = CAM.project(p), CAM.depth(p)
    a, b, c = T2[:, 0], T2[:, 1], T2[:, 2]
    v0, v1, v2 = b - a, c - a, q - a
    den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
    ok = np.abs(den) > 1e-12
    den = np.where(ok, den, 1.0)
    l1 = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / den
    l2 = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / den
    l0 = 1 - l1 - l2
    inside = ok & (l0 >= -1e-9) & (l1 >= -1e-9) & (l2 >= -1e-9)
    dz = l0 * TD[:, 0] + l1 * TD[:, 1] + l2 * TD[:, 2]
    return bool(np.any(inside & (dz > d + eps)))


assert not any(hidden(torus(p)) for p in list(A) + list(B))

ALT = ("Two panels. (a) A torus with two dots p 0 and p. A short solid path joins them. A dashed path leaves p 0, "
       "goes once round the ring and ends at p. (b) A slanted lattice with one shaded parallelogram with "
       "corners 0, 1 and tau. From one dot a short solid path ends at a dot and a long dashed path ends at a "
       "second dot, one unit to the right of the first.")


@figure("g6-ajac-opening", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.25), share=False, view=(AZ, EL), alt=ALT)
def plot(a, b):
    for q in sorted(FACES, key=lambda q: float(CAM.depth(q.mean(axis=0)))):
        n = np.cross(q[2] - q[0], q[3] - q[1])
        n = n / np.linalg.norm(n)
        if float(n @ CAM.eye) < -0.05:
            continue
        col = tint("accent", 0.5 + 0.42 * max(0.0, float(n @ LIGHT)))
        a.path(q, color=col, width=0.25, closed=True, fill=col, layer=1)
    a.path([torus(p) for p in A], color="ink", width=1.3)
    a.path([torus(p) for p in B], color="ink", width=1.0, dash="dashed")
    a.point(torus(A[0]), "p_0", pos="below left", r=1.9)
    a.point(torus(A[-1]), "p", pos="left", r=1.9)

    b.region([plane(p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], color="accent", k=0.86, edge="muted", width=0.5)
    for n in (0, 1):
        for m in (0, 1, 2):
            b.point(plane((m, n)), r=1.3, color="muted")
    b.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    b.label((1, 0), "1", pos="below", size="footnotesize", gap=4)
    b.label(plane((0, 1)), r"\tau", pos="above", size="footnotesize", gap=4)
    b.path([plane(p) for p in A], color="ink", width=1.3)
    b.path([plane(p) for p in B], color="ink", width=1.0, dash="dashed")
    z, w = plane(A[0]), plane(A[-1])
    b.point(z, r=1.9)
    b.label(z, r"\tilde p_0", pos="left", size="footnotesize", gap=4)
    b.point(w, r=1.9)
    b.label(w, r"\tilde p", pos="above", size="footnotesize", gap=4)
    b.point((w[0] + 1, w[1]), r=1.9)
    b.label((w[0] + 1, w[1]), r"\tilde p + 1", pos="right", size="footnotesize", gap=4)
