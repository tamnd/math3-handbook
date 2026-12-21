"""G5, Chapter 12, fig:lef-flow. A flow on the torus with no stationary point, and a flow on the sphere.

(a) The flow phi_t(x) = x + t c on R^2 / Z^2 with c = (1, sqrt 2). The orbit of (0, 0.15) for 0 <= t <= 3 is cut where
it leaves the unit square and continued from the opposite side, so it appears as parallel segments of slope sqrt 2;
arrows on some segments show the direction. (b) The flow of v(x) = (-x_2, x_1, 0) on S^2, drawn as in
fig:lef-rotation from the elevation 18 degrees: three circles of latitude with arrows, and the two stationary poles.
The program checks that the torus flow moves every point (|c| > 0 and c is not in Z^2 for 0 < t < 1, and the
segments all have slope sqrt 2) and that v vanishes on the sampled sphere only at the poles.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([1.0, math.sqrt(2)])


def orbit_segments(x0, t1):
    segs, x, t = [], np.array(x0, float), 0.0
    while t < t1 - 1e-12:
        steps = [((1.0 if C[i] > 0 else 0.0) - x[i]) / C[i] for i in range(2)]
        dt = min(min(steps), t1 - t)
        y = x + dt * C
        segs.append((x.copy(), y.copy()))
        t += dt
        x = y - np.floor(y + 1e-12)
    return segs


SEGS = orbit_segments((0.0, 0.15), 3.0)
for p, q in SEGS:
    assert abs((q[1] - p[1]) / (q[0] - p[0]) - math.sqrt(2)) < 1e-9
    assert np.all(p >= -1e-9) and np.all(q <= 1 + 1e-9)
for t in np.linspace(0.01, 0.99, 99):
    assert not np.allclose(t * C, np.round(t * C))

EL = math.radians(18)
TOWARD = np.array([0.0, -math.cos(EL), math.sin(EL)])
RIGHT = np.array([1.0, 0.0, 0.0])
UP = np.cross(TOWARD, RIGHT)


def proj(p):
    p = np.asarray(p, float)
    return np.stack([p @ RIGHT, p @ UP], axis=-1)


rng = np.random.default_rng(2)
Q = rng.normal(size=(3000, 3))
Q /= np.linalg.norm(Q, axis=1)[:, None]
vn = np.hypot(Q[:, 0], Q[:, 1])
assert np.all(vn > 0)
for pole in ((0, 0, 1.0), (0, 0, -1.0)):
    assert np.allclose((-pole[1], pole[0], 0), 0)


def latitude(z0, n=241):
    r = math.sqrt(1 - z0 * z0)
    s = np.linspace(0, 2 * math.pi, n)
    return np.stack([r * np.cos(s), r * np.sin(s), np.full_like(s, z0)], axis=1)


def runs(c):
    vis = c @ TOWARD > 0
    out, start = [], 0
    for k in range(1, len(c) + 1):
        if k == len(c) or vis[k] != vis[start]:
            out.append((proj(c[start:min(k + 1, len(c))]), bool(vis[start])))
            start = k
    return out


ALT = ("Two pictures. Left: the unit square crossed by parallel segments of slope root two, the pieces of one "
       "orbit of a straight line flow on the torus, with arrows; no point stands still. Right: a sphere with three "
       "circles of latitude carrying arrows that turn about the vertical axis, and dots at the two poles, which "
       "stand still.")


@figure("g5-lef-flow", size=(FULL * 0.85, 2.0), panels=2, share=False, alt=ALT)
def plot(a, b):
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    for k, (p, q) in enumerate(SEGS):
        a.segment(p, q, color="accent", width=1.0)
        if np.linalg.norm(q - p) > 0.35:
            m = 0.5 * (p + q)
            d = (q - p) / np.linalg.norm(q - p)
            a.arrow(m - 0.06 * d, m + 0.06 * d, color="accent", width=1.0)
    a.label((0, 0), "0", pos="below left", size="footnotesize")
    a.label((1, 1), "(1, 1)", pos="above", size="footnotesize")
    a.view(-0.2, 1.2, -0.2, 1.2)

    b.circle((0, 0), 1.0, color="ink", width=0.8)
    for z0 in (0.6, 0.0, -0.6):
        for run, on in runs(latitude(z0)):
            b.path(run, color="muted", width=0.6 if on else 0.45, dash="solid" if on else "dashed")
        r = math.sqrt(1 - z0 * z0)
        for s in (math.radians(-110), math.radians(-60)):
            p = np.array([r * math.cos(s), r * math.sin(s), z0])
            q = np.array([r * math.cos(s + 0.35), r * math.sin(s + 0.35), z0])
            b.arrow(proj(p), proj(q), color="accent", width=1.0)
    b.point(proj([0, 0, 1]), r=2.2)
    b.point(proj([0, 0, -1]), r=2.2, hollow=True)
    b.view(-1.25, 1.25, -1.3, 1.3)
