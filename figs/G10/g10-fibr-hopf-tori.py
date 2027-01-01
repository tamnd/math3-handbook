"""G10, Chapter 2, fig:fibr-hopf-tori. Fibres of the Hopf map on three nested tori.

A point of S^3 is (z, w) = (x1 + i x2, x3 + i x4), and the stereographic projection from (0, -i) is
P(x) = (x1, x2, x3) / (1 + x4), as in eq:hhgp-stereo. The points with |z| = a and |w| = b, a^2 + b^2 = 1, form a
torus in S^3, and P maps it onto the torus of revolution about the x3 axis with the radius 1/a of its core circle
and the radius b/a of its tube. The Hopf map sends (z, w) to [z : w]; the torus is the preimage of the circle of
latitude |z|^2 = a^2 on S^2, and the fibres through (a e^(i u), b) for several u lie on it. The tori are drawn for
a^2 = 0.93, 0.78 and 0.6 in the three series colours, with 6, 7 and 8 fibres. The view is orthographic with
azimuth -30 and elevation 50 degrees, so the hole of the tori faces the eye. The curves are cut into short runs, the runs are drawn from the back to the front,
and each run is laid on a white halo that stops short of its two ends, so a nearer strand hides a farther one. The program checks that each fibre
lies on its torus, that two fibres on one torus and two fibres on different tori have the Gauss linking number 1,
and that each fibre goes once around the tube and once around the axis.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 160          # the samples of a drawn fibre
NC = 480         # the samples of a fibre for the checks
LEVELS = [(0.93, 6, "series1"), (0.78, 7, "series2"), (0.6, 8, "series3")]


def fibre(z0, w0, n):
    """The image under P of the fibre {(e^(it) z0, e^(it) w0)} of the Hopf map, with n + 1 samples."""
    t = np.linspace(0, 2 * math.pi, n + 1)
    z, w = np.exp(1j * t) * z0, np.exp(1j * t) * w0
    x = np.stack([z.real, z.imag, w.real, w.imag], axis=1)
    assert np.allclose(np.sum(x * x, axis=1), 1)
    return x[:, :3] / (1 + x[:, 3:4])


def link(p, q):
    dp = np.roll(p, -1, axis=0) - p
    dq = np.roll(q, -1, axis=0) - q
    r = p[:, None, :] - q[None, :, :]
    cr = np.cross(dp[:, None, :], dq[None, :, :])
    return np.sum(np.einsum("ijk,ijk->ij", r, cr) / np.linalg.norm(r, axis=2) ** 3) / (4 * math.pi)


def winding(angles):
    d = np.diff(np.unwrap(angles))
    return round(float(np.sum(d)) / (2 * math.pi))


CURVES, CHECK = [], []
for c, k, col in LEVELS:
    a, b = math.sqrt(c), math.sqrt(1 - c)
    R, rho = 1 / a, b / a
    fib = [fibre(a * np.exp(2j * math.pi * j / k), b, NC) for j in range(k)]
    for j, f in enumerate(fib):
        # on the torus of revolution with the core radius R and the tube radius rho
        assert np.allclose((np.hypot(f[:, 0], f[:, 1]) - R) ** 2 + f[:, 2] ** 2, rho ** 2)
        # once around the axis and once around the tube
        assert abs(winding(np.arctan2(f[:, 1], f[:, 0]))) == 1
        assert abs(winding(np.arctan2(f[:, 2], np.hypot(f[:, 0], f[:, 1]) - R))) == 1
        CURVES.append((fibre(a * np.exp(2j * math.pi * j / k), b, N), col))
        CHECK.append(f)
    assert abs(abs(link(fib[0][:-1], fib[1][:-1])) - 1) < 0.02
# two fibres on different tori link once as well
assert abs(abs(link(CHECK[0][:-1], CHECK[-1][:-1])) - 1) < 0.02

AZ, EL = math.radians(-30), math.radians(50)
RIGHT = np.array([math.cos(AZ), math.sin(AZ), 0])
TOWARD = np.array([math.sin(AZ) * math.cos(EL), -math.cos(AZ) * math.cos(EL), math.sin(EL)])
UP = np.cross(TOWARD, RIGHT)
assert abs(np.dot(UP, RIGHT)) < 1e-12 and UP[2] > 0


def proj(c):
    return np.stack([c @ RIGHT, c @ UP], axis=1)


RUN = 8
RUNS = []
for f, col in CURVES:
    for s in range(0, N, RUN):
        piece = f[s:s + RUN + 1]
        RUNS.append((float(np.mean(piece @ TOWARD)), piece, col))
RUNS.sort(key=lambda r: r[0])

ALT = ("Three tori, one inside the other, drawn as wire frames of circles in three colours. On each torus several "
       "circles run once around the hole and once around the tube, like the stripes of a twisted ring. The inner "
       "torus is blue and small, the middle one orange, and the outer one teal and larger. Where two circles "
       "cross, a white gap shows which one is in front.")


@figure("g10-fibr-hopf-tori", size=(FULL * 0.8, FULL * 0.8 * 0.62), alt=ALT)
def plot(ax):
    for _, piece, col in RUNS:
        q = proj(piece)
        ax.path(q[1:-1], color="white", width=3.2)
        ax.path(q, color=col, width=1.0)
    allp = np.concatenate([proj(f) for f, _ in CURVES])
    lo, hi = allp.min(axis=0), allp.max(axis=0)
    ax.view(lo[0] - 0.1, hi[0] + 0.1, lo[1] - 0.1, hi[1] + 0.1)
