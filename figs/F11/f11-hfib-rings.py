"""F11, Chapter 9, fig:hfib-rings. Fibers of the Hopf map over one circle of latitude, seen in space.

The Hopf map is h(z, w) = (2 z conj(w), |z|^2 - |w|^2) from the unit sphere of C^2 to the unit sphere of C x R. The
program takes twelve points (c, t) on the circle of latitude t = 0.6 of S^2. For each it finds a point (z, w) with
h(z, w) = (c, t), as the region hopf of examples/F11/coverings does, and turns it by e^(is). It sends each ring to
R^3 by the stereographic projection from the point (0, i), and draws it through a camera, in pieces sorted from
back to front, each on a white halo that stops short of its ends, so that the crossings show which ring is in front.

The program checks that each sample point lies on S^3 and over its point of S^2, that each ring lies on the torus
of revolution with the center radius 1/|z| and the tube radius |w|/|z|, and that two neighboring rings and two
opposite rings have the double sum of Gauss within 0.01 of 1 in absolute value, so that they link once.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure

W, H = 4.25, 2.6
T = 0.6                       # the latitude on S^2
NR, M = 12, 240                # the number of rings and the number of points on each
AZ, EL = math.radians(-60), math.radians(62)
RIGHT = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
UP = np.array([-math.sin(EL) * math.cos(AZ), -math.sin(EL) * math.sin(AZ), math.cos(EL)])
EYE = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
assert abs(RIGHT @ UP) < 1e-12 and abs(RIGHT @ EYE) < 1e-12 and abs(UP @ EYE) < 1e-12


def hopf(z, w):
    return 2 * z * w.conjugate(), abs(z) ** 2 - abs(w) ** 2


def ring(c, t):
    z = complex(math.sqrt((1 + t) / 2), 0)
    w = c.conjugate() / (2 * z)
    pts = []
    for j in range(M):
        lam = cmath.exp(2j * math.pi * j / M)
        a, b = lam * z, lam * w
        assert abs(abs(a) ** 2 + abs(b) ** 2 - 1) < 1e-12            # on S^3
        hc, ht = hopf(a, b)
        assert abs(hc - c) < 1e-12 and abs(ht - t) < 1e-12           # over (c, t)
        d = 1 - b.imag
        pts.append([a.real / d, a.imag / d, b.real / d])
    return np.array(pts), abs(z), abs(w)


def gauss(p, q):
    """The double sum of Gauss over the edges of two closed polygons, as Linking in the region hopf."""
    a0, a1 = p, np.roll(p, -1, axis=0)
    b0, b1 = q, np.roll(q, -1, axis=0)
    r = (a0 + a1)[:, None, :] / 2 - (b0 + b1)[None, :, :] / 2
    cr = np.cross((a1 - a0)[:, None, :], (b1 - b0)[None, :, :])
    return float(np.sum(np.sum(r * cr, axis=2) / np.linalg.norm(r, axis=2) ** 3) / (4 * math.pi))


RINGS = []
for k in range(NR):
    c = math.sqrt(1 - T * T) * cmath.exp(2j * math.pi * k / NR)
    pts, r, s = ring(c, T)
    rho = np.hypot(pts[:, 0], pts[:, 1])
    assert np.allclose((rho - 1 / r) ** 2 + pts[:, 2] ** 2, (s / r) ** 2)    # on the torus
    RINGS.append(pts)
assert abs(abs(gauss(RINGS[0], RINGS[1])) - 1) < 0.01
assert abs(abs(gauss(RINGS[0], RINGS[NR // 2])) - 1) < 0.01

COLORS = ["series1", "series2", "series3", "series4", "series5"]
STEP = 12
PIECES = []
for k, pts in enumerate(RINGS):
    for i in range(0, M, STEP):
        idx = [(i + j) % M for j in range(STEP + 1)]
        q = pts[idx]
        PIECES.append((float(np.mean(q @ EYE)), np.stack([q @ RIGHT, q @ UP], axis=1), COLORS[k % 5]))
PIECES.sort(key=lambda x: x[0])
ALL = np.concatenate([p[1] for p in PIECES])
X0, X1 = ALL[:, 0].min(), ALL[:, 0].max()
Y0, Y1 = ALL[:, 1].min(), ALL[:, 1].max()
PAD = 0.08 * (X1 - X0)

ALT = ("Twelve closed rings in space, in five colors that repeat. Each ring passes once through each other ring, and "
       "together they wind around a hidden torus, like the strands of a twisted rope bent into a circle.")


@figure("f11-hfib-rings", size=(W, H), alt=ALT)
def rings(c):
    c.view(X0 - PAD, X1 + PAD, Y0 - PAD, Y1 + PAD)
    for _, q, col in PIECES:
        c.path(q[2:-2], color="white", width=3.4)
        c.path(q, color=col, width=1.0)
