"""G5, Chapter 12, fig:lef-rotation. A rotation and the antipodal map of the sphere.

The sphere is drawn by orthographic projection from the elevation 18 degrees, the front parts solid and the back
parts dashed. (a) The rotation rho about the vertical axis by a quarter turn: three circles of latitude (z = 0.6, 0,
-0.6), each with arrows along the rotation, the dashed axis, and the fixed poles N and S
(S is behind, so hollow). (b) The antipodal map a:
three pairs of points x, -x joined through the centre by thin dashed segments; the front point is solid and the
back point hollow. The program checks that rho moves every sampled point except the poles, and that a moves every
sampled point.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

EL = math.radians(18)
TOWARD = np.array([0.0, -math.cos(EL), math.sin(EL)])
RIGHT = np.array([1.0, 0.0, 0.0])
UP = np.cross(TOWARD, RIGHT)
assert UP[2] > 0


def proj(p):
    p = np.asarray(p, float)
    return np.stack([p @ RIGHT, p @ UP], axis=-1)


def rho(p):
    c, s = 0.0, 1.0
    return np.stack([c * p[..., 0] - s * p[..., 1], s * p[..., 0] + c * p[..., 1], p[..., 2]], axis=-1)


rng = np.random.default_rng(12)
Q = rng.normal(size=(4000, 3))
Q /= np.linalg.norm(Q, axis=1)[:, None]
POLES = np.array([[0, 0, 1.0], [0, 0, -1.0]])
assert np.allclose(rho(POLES), POLES)
moved = np.linalg.norm(rho(Q) - Q, axis=1)
assert np.all((moved > 1e-6) | (np.abs(Q[:, 2]) > 1 - 1e-9))
assert np.all(np.linalg.norm(-Q - Q, axis=1) > 1.9)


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


def sphere(ax, lats=(0.0,)):
    ax.circle((0, 0), 1.0, color="ink", width=0.8)
    for z0 in lats:
        for run, on in runs(latitude(z0)):
            ax.path(run, color="muted", width=0.6 if on else 0.45, dash="solid" if on else "dashed")


ALT = ("Two pictures of a sphere. Left: three circles of latitude with arrows that turn about a dashed vertical "
       "axis, and dots at the north pole N and the south pole S, which stay fixed. Right: three pairs of opposite "
       "points joined by dashed segments through the centre; each point x is sent to minus x.")


@figure("g5-lef-rotation", size=(FULL * 0.8, 2.0), panels=2, share=False, alt=ALT)
def plot(a, b):
    sphere(a, (0.6, 0.0, -0.6))
    a.segment(proj([0, 0, -1.3]), proj([0, 0, 1.3]), color="muted", width=0.5, dash="dashed")
    for z0 in (0.6, 0.0, -0.6):
        r = math.sqrt(1 - z0 * z0)
        for s in (math.radians(-110), math.radians(-60)):
            p = np.array([r * math.cos(s), r * math.sin(s), z0])
            q = np.array([r * math.cos(s + 0.35), r * math.sin(s + 0.35), z0])
            assert p @ TOWARD > 0
            a.arrow(proj(p), proj(q), color="accent", width=1.0)
    a.point(proj(POLES[0]), "N", pos="above right", r=2.2)
    a.point(proj(POLES[1]), "S", pos="below right", r=2.2, hollow=True)
    a.view(-1.25, 1.25, -1.35, 1.35)

    sphere(b)
    pairs = [np.array(v, float) for v in ((0.55, -0.6, 0.58), (-0.85, -0.45, 0.15), (0.25, -0.75, -0.6))]
    for k, x in enumerate(pairs):
        x = x / np.linalg.norm(x)
        assert x @ TOWARD > 0
        b.segment(proj(x), proj(-x), color="muted", width=0.5, dash="dashed")
        b.point(proj(x), "x" if k == 0 else None, pos="above right", color="accent", r=2.0)
        b.point(proj(-x), "a(x)" if k == 0 else None, pos="below left", color="accent", r=2.0, hollow=True)
    b.point((0, 0), r=1.2, color="muted")
    b.view(-1.25, 1.25, -1.35, 1.35)
