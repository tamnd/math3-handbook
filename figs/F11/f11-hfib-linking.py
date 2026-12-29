"""F11, Chapter 9, fig:hfib-linking. Two linked fibers of the Hopf map under the stereographic projection.

The Hopf map is h(z, w) = (2 z conj(w), |z|^2 - |w|^2). Its fiber over (0, 1) is the circle of points (l, 0) and its
fiber over (1, 0) is the circle of points (l z0, l w0) with z0 = w0 = 1 / sqrt(2), for |l| = 1. The program sends
both to R^3 by the stereographic projection (z, w) -> (Re z, Im z, Re w) / (1 - Im w) from the point (0, i), and
draws them through a camera that looks down on the horizontal plane from the side of negative x, so that the second
circle is seen nearly face on. The first fiber is the unit circle in the horizontal plane; its disk is shaded. The
second fiber is a circle in the plane x = z. Where the second circle is below the plane and the disk hides it from
the camera, it is dashed. The program finds the two points where the circles cross on the page and draws the circle
that is in front there once more, on a white halo, so that each crossing shows which circle is nearer.

The program checks that the sample points lie on S^3 and over their points of S^2, that the second circle meets
the plane at (0, -(sqrt 2 - 1), 0), inside the unit circle, and at (0, sqrt 2 + 1, 0), outside it, and that the
double sum of Gauss of the two circles is within 0.001 of 1 in absolute value. It also checks that the circles
cross twice on the page.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure, tint

W, H = 4.25, 2.5
M = 360
AZ, EL = math.radians(150), math.radians(38)
RIGHT = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
UP = np.array([-math.sin(EL) * math.cos(AZ), -math.sin(EL) * math.sin(AZ), math.cos(EL)])
EYE = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
assert abs(RIGHT @ UP) < 1e-12 and abs(RIGHT @ EYE) < 1e-12 and abs(UP @ EYE) < 1e-12


def hopf(z, w):
    return 2 * z * w.conjugate(), abs(z) ** 2 - abs(w) ** 2


def fiber(z, w, c, t):
    pts = []
    for j in range(M):
        lam = cmath.exp(2j * math.pi * j / M)
        a, b = lam * z, lam * w
        assert abs(abs(a) ** 2 + abs(b) ** 2 - 1) < 1e-12
        hc, ht = hopf(a, b)
        assert abs(hc - c) < 1e-12 and abs(ht - t) < 1e-12
        d = 1 - b.imag
        pts.append([a.real / d, a.imag / d, b.real / d])
    return np.array(pts)


def gauss(p, q):
    a0, a1 = p, np.roll(p, -1, axis=0)
    b0, b1 = q, np.roll(q, -1, axis=0)
    r = (a0 + a1)[:, None, :] / 2 - (b0 + b1)[None, :, :] / 2
    cr = np.cross((a1 - a0)[:, None, :], (b1 - b0)[None, :, :])
    return float(np.sum(np.sum(r * cr, axis=2) / np.linalg.norm(r, axis=2) ** 3) / (4 * math.pi))


ONE = fiber(1, 0j, 0, 1.0)
R2 = 1 / math.sqrt(2)
TWO = fiber(complex(R2), complex(R2), 1, 0.0)
assert np.allclose(ONE[:, 2], 0) and np.allclose(np.hypot(ONE[:, 0], ONE[:, 1]), 1)
assert np.allclose(TWO[:, 0], TWO[:, 2])                                  # the plane x = z
IN, OUT = np.array([0, -(math.sqrt(2) - 1), 0]), np.array([0, math.sqrt(2) + 1, 0])
assert np.allclose(TWO[3 * M // 4], IN) and np.allclose(TWO[M // 4], OUT)
assert abs(abs(gauss(ONE, TWO)) - 1) < 1e-3


def hidden(p):
    """Below the plane, with the line of sight to the camera through the unit disk."""
    if p[2] >= 0:
        return False
    q = p + (-p[2] / EYE[2]) * EYE
    return math.hypot(q[0], q[1]) < 1


def proj(q):
    return np.stack([q @ RIGHT, q @ UP], axis=1)


HID = [hidden(p) for p in TWO]
assert HID[3 * M // 4 + 3] != HID[3 * M // 4 - 3]          # one side of IN is hidden, the other is not
SOLID, DASHED, run = [], [], [0]
for j in range(1, M + 1):                                    # cut the second circle where it enters or leaves the disk
    run.append(j % M)
    if HID[j % M] != HID[run[0]] or j == M:
        (DASHED if HID[run[0]] else SOLID).append(run)
        run = [j % M]
P1, P2 = proj(ONE), proj(TWO)


def crossings():
    """The points where the two circles cross on the page, with the circle in front there and its index."""
    out = []
    for i in range(M):
        a0, a1 = P1[i], P1[(i + 1) % M]
        for j in range(M):
            b0, b1 = P2[j], P2[(j + 1) % M]
            m = np.array([a1 - a0, b0 - b1]).T
            if abs(np.linalg.det(m)) < 1e-12:
                continue
            s, t = np.linalg.solve(m, b0 - a0)
            if 0 <= s < 1 and 0 <= t < 1:
                d1 = ((1 - s) * ONE[i] + s * ONE[(i + 1) % M]) @ EYE
                d2 = ((1 - t) * TWO[j] + t * TWO[(j + 1) % M]) @ EYE
                out.append(("ONE", i) if d1 > d2 else ("TWO", j))
    return out


CROSS = crossings()
assert len(CROSS) == 2 and not any(n == "TWO" and HID[j] for n, j in CROSS)
SRC, PROJ = {"ONE": ONE, "TWO": TWO}, {"ONE": P1, "TWO": P2}
OVER = [PROJ[n][[(j + d) % M for d in range(-8, 9)]] for n, j in CROSS]
COLS = [("ink" if n == "ONE" else "accent") for n, _ in CROSS]
ALL = np.concatenate([P1, P2])
X0, X1, Y0, Y1 = ALL[:, 0].min(), ALL[:, 0].max(), ALL[:, 1].min(), ALL[:, 1].max()
L1 = P1[int(np.argmax(P1[:, 0]))]
L2 = P2[int(np.argmin(P2[:, 0]))]

ALT = ("A shaded flat disk seen from above, bounded by a black circle: the fiber over (0, 1). A colored circle in "
       "a tilted plane passes down through the disk at one point inside the black circle, runs under the disk "
       "(dashed), comes up outside the black circle, and closes over it. The two circles are linked once.")


@figure("f11-hfib-linking", size=(W, H), alt=ALT)
def linking(c):
    c.view(X0 - 0.75, X1 + 0.75, Y0 - 0.1, Y1 + 0.1)
    c.path(P1, color=None, fill=tint("muted", 0.88), closed=True)
    for r in DASHED:
        c.path(P2[r], color="accent", width=0.9, dash="dashed")
    c.path(P1, color="ink", width=1.1, closed=True)
    for r in SOLID:
        c.path(P2[r], color="accent", width=1.1)
    for q, col in zip(OVER, COLS):                          # the circle in front at each crossing, on a halo
        c.path(q[3:-3], color="white", width=3.6)
        c.path(q, color=col, width=1.1)
    for p in (IN, OUT):
        c.point(proj(p[None, :])[0], r=1.7, color="accent")
    c.label(L1, r"h^{-1}(0, 1)", pos="right", size="footnotesize")
    c.label(L2, r"h^{-1}(1, 0)", pos="left", size="footnotesize", color="accent")
