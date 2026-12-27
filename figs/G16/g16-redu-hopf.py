"""G16, Chapter 6, fig:redu-hopf. Circles of the action on S^3 in stereographic projection, and the reduced sphere.

The orbit of z under t . z = e^{-2 pi i t} z goes to a point of the sphere by h(z) = (2 z_1 conj(z_2), |z_1|^2 - |z_2|^2).
The program asserts that h is constant on each drawn orbit, that all orbits over one circle of latitude lie on one
torus, and that two orbits are linked once (by the Gauss integral).
"""

import math

import numpy as np

from mhb.figlib import figure, style

LATS = ((0.55, "series2", 8), (0.0, "series1", 9), (-0.55, "series5", 8))
EL = math.radians(28)
VIEW = np.array([math.cos(EL), 0.0, math.sin(EL)])
flat = lambda p: np.stack([p[..., 1], -math.sin(EL) * p[..., 0] + math.cos(EL) * p[..., 2]], axis=-1)


def start(h, a):
    """A point of S^3 over the point of the sphere with the height h and the longitude a."""
    return np.array([math.sqrt((1 + h) / 2) * np.exp(1j * a), math.sqrt((1 - h) / 2)])


def orbit(h, a, n=120):
    t = np.arange(n + 1) / n
    return np.exp(-2j * math.pi * t)[:, None] * start(h, a)


def hopf(z):
    w = 2 * z[..., 0] * np.conj(z[..., 1])
    return np.stack([w.real, w.imag, abs(z[..., 0]) ** 2 - abs(z[..., 1]) ** 2], axis=-1)


def stereo(z):
    """From the point z_1 = i, which lies on no drawn orbit. The circle z_1 = 0 becomes the unit circle of a plane."""
    x = np.stack([z[..., 1].real, z[..., 1].imag, z[..., 0].real, z[..., 0].imag], axis=-1)
    return x[..., :3] / (1 - x[..., 3:])


def linking(p, q):
    dp, dq = np.diff(p, axis=0), np.diff(q, axis=0)
    mp, mq = (p[1:] + p[:-1]) / 2, (q[1:] + q[:-1]) / 2
    r = mp[:, None] - mq[None]
    c = np.cross(dp[:, None], dq[None])
    return (np.einsum("ijk,ijk->ij", r, c) / np.linalg.norm(r, axis=-1) ** 3).sum() / (4 * math.pi)


CIRCLES = []
for h, col, n in LATS:
    for a in 2 * math.pi * np.arange(n) / n:
        z = orbit(h, a)
        base = hopf(z)
        assert np.allclose(base, [math.sqrt(1 - h * h) * math.cos(a), math.sqrt(1 - h * h) * math.sin(a), h])
        p = stereo(z)
        rho = np.hypot(p[:, 0], p[:, 1])
        c = math.sqrt(2 / (1 - h))
        assert np.allclose((rho - c) ** 2 + p[:, 2] ** 2, c * c - 1)
        CIRCLES.append((p, col, base[0]))
assert math.isclose(abs(linking(CIRCLES[0][0], CIRCLES[1][0])), 1, abs_tol=0.01)
assert math.isclose(abs(linking(CIRCLES[0][0], CIRCLES[-1][0])), 1, abs_tol=0.01)

ALT = ("Two panels. On the left three families of linked circles in space, blue, orange and red, that wind around one "
       "vertical axis like the circles on three nested tori. On the right a sphere with three circles of latitude in the "
       "same colors and dots on them, one dot for each circle on the left.")


@figure("g16-redu-hopf", size=(5.3, 2.6), panels=2, alt=ALT)
def draw(a, b):
    parts = []
    for p, col, _ in CIRCLES:
        for i in range(0, 120, 8):
            q = p[i:i + 9:2]
            parts.append((float((q @ VIEW).mean()), flat(q), col))
    for _, q, col in sorted(parts, key=lambda s: s[0]):
        a.path(q, color="white", width=2.0)
        a.path(q, color=col, width=0.8)
    ball = lambda h, w: flat(np.stack([math.sqrt(1 - h * h) * np.cos(w), math.sqrt(1 - h * h) * np.sin(w), h + 0 * w], -1))
    b.circle((0, 0), 1, color="ink", width=style.VECTOR)
    for h, col, _ in LATS:
        e = math.acos(max(-1, min(1, -math.tan(EL) * h / math.sqrt(1 - h * h))))
        b.path(ball(h, np.linspace(e, 2 * math.pi - e, 60)), color=col, width=style.CTRL, dash="dashed")
        b.path(ball(h, np.linspace(-e, e, 60)), color=col, width=1.1)
    for _, col, x in CIRCLES:
        b.point(flat(x), color=col, r=1.7, hollow=bool(VIEW @ x < -1e-9))
    b.view(-1.25, 1.25, -1.2, 1.2)
    a.caption = "orbits in the level"
    b.caption = "the reduced space"
