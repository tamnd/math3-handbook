"""G10, Chapter 1, fig:hhgp-opening-fibres. Two fibres of the Hopf map after a stereographic projection.

A point of S^3 is (z, w) = (x1 + i x2, x3 + i x4), and the projection from the point (0, -i) is
P(x) = (x1, x2, x3) / (1 + x4), as in eq:hhgp-stereo. The fibre over [1 : 0] is w = 0, the unit circle in the plane
x3 = 0 (first series colour). The fibre over [1 : 1] is z = w = e^(i t) / sqrt(2), with the image
(cos t, sin t, cos t) / (sqrt(2) + sin t), a circle in the plane x1 = x3 (second series colour). The view is
orthographic with azimuth -30 and elevation 28 degrees. Both curves are drawn, and then at each crossing of the two
images the nearer piece is drawn again over a white halo. The program checks that each image is a planar circle,
that the second circle meets the plane x3 = 0 once inside and once outside the unit disc, and that the Gauss linking
integral of the two fibres is +1 or -1 to two decimals.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 721)


def fibre(z0, w0):
    """The image of the fibre {(e^(it) z0, e^(it) w0)} of the Hopf map."""
    z, w = np.exp(1j * T) * z0, np.exp(1j * T) * w0
    x = np.stack([z.real, z.imag, w.real, w.imag], axis=1)
    assert np.allclose(np.sum(x * x, axis=1), 1)
    return x[:, :3] / (1 + x[:, 3:4])


A = fibre(1, 0)
B = fibre(1 / math.sqrt(2), 1 / math.sqrt(2))
assert np.allclose(A[:, 2], 0) and np.allclose(np.linalg.norm(A, axis=1), 1)
assert np.allclose(B[:, 0], B[:, 2])
assert np.allclose(B, np.stack([np.cos(T), np.sin(T), np.cos(T)], axis=1) / (math.sqrt(2) + np.sin(T))[:, None])


def circle_fit(c):
    """The centre and the radius of a planar closed curve, with a check that it is a circle."""
    m = c.mean(axis=0)
    _, s, vt = np.linalg.svd(c - m)
    assert s[2] / s[0] < 1e-9
    q = (c - m) @ vt[:2].T
    # a circle x^2 + y^2 + D x + E y + F = 0 through all points
    M = np.stack([q[:, 0], q[:, 1], np.ones(len(q))], axis=1)
    sol, *_ = np.linalg.lstsq(M, -(q[:, 0] ** 2 + q[:, 1] ** 2), rcond=None)
    ctr = -sol[:2] / 2
    r = math.sqrt(ctr @ ctr - sol[2])
    assert np.allclose(np.linalg.norm(q - ctr, axis=1), r, atol=1e-9)
    return m + ctr @ vt[:2], r


circle_fit(A[:-1])
circle_fit(B[:-1])
# the second circle meets the plane x3 = 0 at t = pi/2 and t = -pi/2
inside = np.array([0, 1, 0]) / (math.sqrt(2) + 1)
outside = np.array([0, -1, 0]) / (math.sqrt(2) - 1)
assert np.linalg.norm(inside) < 1 < np.linalg.norm(outside)


def link(a, b):
    da = np.roll(a, -1, axis=0) - a
    db = np.roll(b, -1, axis=0) - b
    r = a[:, None, :] - b[None, :, :]
    cr = np.cross(da[:, None, :], db[None, :, :])
    return np.sum(np.einsum("ijk,ijk->ij", r, cr) / np.linalg.norm(r, axis=2) ** 3) / (4 * math.pi)


assert abs(abs(link(A[:-1], B[:-1])) - 1) < 0.01

AZ, EL = math.radians(-30), math.radians(28)
RIGHT = np.array([math.cos(AZ), math.sin(AZ), 0])
TOWARD = np.array([math.sin(AZ) * math.cos(EL), -math.cos(AZ) * math.cos(EL), math.sin(EL)])
UP = np.cross(TOWARD, RIGHT)
assert abs(np.dot(UP, RIGHT)) < 1e-12 and UP[2] > 0
# neither circle is seen edge on: the planes x3 = 0 and x1 = x3 both face the eye
assert TOWARD[2] > 0.4 and abs(TOWARD @ np.array([1, 0, -1])) / math.sqrt(2) > 0.4


def proj(c):
    return np.stack([c @ RIGHT, c @ UP], axis=1)


CURVES = [(A, "series1", 1.4), (B, "series2", 1.4)]


def cross(p, q, r, s):
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    if abs(d) < 1e-14:
        return None
    u = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    v = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    return (u, v) if 0 <= u <= 1 and 0 <= v <= 1 else None


def overs():
    """For each crossing of the two images: the depth, the index of the nearer curve and its segment."""
    out = []
    a, b = CURVES[0][0], CURVES[1][0]
    pa, pb = proj(a), proj(b)
    for k in range(len(a) - 1):
        for m in range(len(b) - 1):
            uv = cross(pa[k], pa[k + 1], pb[m], pb[m + 1])
            if uv is None:
                continue
            da = (a[k] + uv[0] * (a[k + 1] - a[k])) @ TOWARD
            db = (b[m] + uv[1] * (b[m + 1] - b[m])) @ TOWARD
            out.append((max(da, db), 0, k) if da > db else (max(da, db), 1, m))
    return sorted(out)


OVERS = overs()
assert len(OVERS) >= 2


def near(c, k, r):
    p = proj(c)
    lo, hi = k, k + 1
    while lo > 0 and np.linalg.norm(p[lo - 1] - p[k]) < r:
        lo -= 1
    while hi < len(p) - 1 and np.linalg.norm(p[hi + 1] - p[k]) < r:
        hi += 1
    return p[lo:hi + 1]


ALT = ("A blue circle seen at a slant, and an orange circle that is tilted and passes once through the inside of "
       "the blue circle. The two circles are linked like two rings of a chain; at each place where one drawn "
       "curve crosses the other, a gap in the curve behind shows which one is in front.")


@figure("g10-hhgp-hopf-fibres", size=(FULL * 0.6, FULL * 0.6 * 0.8), alt=ALT)
def plot(ax):
    for c, col, w in CURVES:
        ax.path(proj(c), color=col, width=w)
    for _, i, k in OVERS:
        c, col, w = CURVES[i]
        ax.path(near(c, k, 0.12), color="white", width=w + 3.2)
        ax.path(near(c, k, 0.16), color=col, width=w)
    pa, pb = proj(A), proj(B)
    lo = np.minimum(pa.min(axis=0), pb.min(axis=0))
    hi = np.maximum(pa.max(axis=0), pb.max(axis=0))
    ax.view(lo[0] - 0.2, hi[0] + 0.2, lo[1] - 0.2, hi[1] + 0.2)
