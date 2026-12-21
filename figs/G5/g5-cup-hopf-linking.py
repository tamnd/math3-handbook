"""G5, Chapter 10, fig:cup-hopf-linking. Fibres of the map of Hopf after a stereographic projection.

A point of S^3 is x = (Re z1, Im z1, Re z2, Im z2), and the projection from the point (0, 0, -1, 0) is
P(x) = (x1, x2, x4) / (1 + x3). The fibre over [1 : 0] is the unit circle in the horizontal plane (blue). The fibre
over [0 : 1] passes through the centre of projection, and its image is the vertical axis (orange). Two more fibres,
over the points [cos(eta) : sin(eta) e^(i phi)] with eta = pi/4 and phi = 0 and pi, are the black circles
(t -> (e^(it) cos(eta), e^(i(t + phi)) sin(eta))). The view is orthographic with azimuth 30 and elevation 30 degrees.
All curves are drawn, and then at each crossing of two images the nearer piece is drawn again over a white halo, from far to near.
The program checks that the images of the fibres lie on circles (or the axis), and that the Gauss linking integral
of each pair of closed fibres is +1 or -1 to two decimals.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 721)


def fibre(eta, phi):
    x = np.stack([math.cos(eta) * np.cos(T), math.cos(eta) * np.sin(T),
                  math.sin(eta) * np.cos(T + phi), math.sin(eta) * np.sin(T + phi)], axis=1)
    assert np.allclose(np.sum(x * x, axis=1), 1)
    return np.stack([x[:, 0], x[:, 1], x[:, 3]], axis=1) / (1 + x[:, 2:3])


CIRCLE = fibre(0, 0)
assert np.allclose(CIRCLE[:, 2], 0) and np.allclose(np.linalg.norm(CIRCLE, axis=1), 1)
FIB = [fibre(math.pi / 4, math.pi * k) for k in range(2)]
AXIS = np.stack([np.zeros(161), np.zeros(161), np.linspace(-2.1, 2.1, 161)], axis=1)
# the fibre over [0 : 1] goes to the axis: x = (0, 0, cos t, sin t) maps to (0, 0, sin t / (1 + cos t))
assert abs(math.sin(1.0) / (1 + math.cos(1.0)) - math.tan(0.5)) < 1e-12


def planar(c):
    m = c.mean(axis=0)
    _, s, _ = np.linalg.svd(c - m)
    return s[2] / s[0] < 1e-9


def link(a, b):
    da = np.roll(a, -1, axis=0) - a
    db = np.roll(b, -1, axis=0) - b
    r = a[:, None, :] - b[None, :, :]
    cr = np.cross(da[:, None, :], db[None, :, :])
    return np.sum(np.einsum("ijk,ijk->ij", r, cr) / np.linalg.norm(r, axis=2) ** 3) / (4 * math.pi)


CLOSED = [CIRCLE] + FIB
for c in FIB:
    assert planar(c[:-1])
for i in range(len(CLOSED)):
    for j in range(i + 1, len(CLOSED)):
        assert abs(abs(link(CLOSED[i][:-1], CLOSED[j][:-1])) - 1) < 0.01

AZ, EL = math.radians(30), math.radians(30)
RIGHT = np.array([math.cos(AZ), math.sin(AZ), 0])
TOWARD = np.array([math.sin(AZ) * math.cos(EL), -math.cos(AZ) * math.cos(EL), math.sin(EL)])
UP = np.cross(TOWARD, RIGHT)
assert abs(np.dot(UP, RIGHT)) < 1e-12 and UP[2] > 0


def proj(c):
    return np.stack([c @ RIGHT, c @ UP], axis=1)


CURVES = [(CIRCLE, "series1", 1.4), (AXIS, "series2", 1.4)] + [(f, "ink", 1.0) for f in FIB]


def cross(p, q, r, s):
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    if abs(d) < 1e-14:
        return None
    u = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    v = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    return (u, v) if 0 <= u <= 1 and 0 <= v <= 1 else None


def overs():
    out = []
    for i, (a, _, _) in enumerate(CURVES):
        for j in range(i + 1, len(CURVES)):
            b = CURVES[j][0]
            pa, pb = proj(a), proj(b)
            for k in range(len(a) - 1):
                lo, hi = pa[k:k + 2].min(axis=0), pa[k:k + 2].max(axis=0)
                cand = np.nonzero((np.maximum(pb[:-1], pb[1:]) >= lo).all(axis=1)
                                  & (np.minimum(pb[:-1], pb[1:]) <= hi).all(axis=1))[0]
                for m in cand:
                    uv = cross(pa[k], pa[k + 1], pb[m], pb[m + 1])
                    if uv is None:
                        continue
                    da = (a[k] + uv[0] * (a[k + 1] - a[k])) @ TOWARD
                    db = (b[m] + uv[1] * (b[m + 1] - b[m])) @ TOWARD
                    out.append((max(da, db), i, k) if da > db else (max(da, db), j, m))
    return sorted(out)


def near(c, k, r):
    p = proj(c)
    lo, hi = k, k + 1
    while lo > 0 and np.linalg.norm(p[lo - 1] - p[k]) < r:
        lo -= 1
    while hi < len(p) - 1 and np.linalg.norm(p[hi + 1] - p[k]) < r:
        hi += 1
    return p[lo:hi + 1]


ALT = ("A horizontal blue circle, a vertical orange line through its centre, and two black circles, each tilted. "
       "Every black circle passes once through the blue circle and once around the orange line, and the two "
       "black circles are linked like two rings of a chain.")


@figure("g5-cup-hopf-linking", size=(FULL * 0.62, FULL * 0.62 * 0.9), alt=ALT)
def plot(ax):
    for c, col, w in CURVES:
        ax.path(proj(c), color=col, width=w)
    for _, i, k in overs():
        c, col, w = CURVES[i]
        ax.path(near(c, k, 0.13), color="white", width=w + 3.2)
        ax.path(near(c, k, 0.17), color=col, width=w)
    ax.view(-2.6, 2.6, -2.25, 2.4)
