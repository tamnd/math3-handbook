"""N20, Chapter 10, fig:vrfd-variation. An arc under a small motion, the curvature vector of a circle, and the ends of a segment.

(a) The arc y = 0.3 - 0.3 x^2 and its image under id + tX with X = (1 - x^2)^2 (0.2 x, 1) and t = 0.3. (b) A circle of radius 1 with H = -x.
The program checks the derivative of the length of the arc against the integral of the divergence along the curve.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = 0.45


def field(p):
    w = np.maximum(1 - p[..., 0] ** 2, 0) ** 2
    return np.stack([0.2 * p[..., 0] * w, w], axis=-1)


def arc(n):
    x = np.linspace(-1.15, 1.15, n)
    return np.stack([x, 0.3 - 0.3 * x * x], axis=1)


def length(p):
    return np.linalg.norm(np.diff(p, axis=0), axis=1).sum()


fine = arc(40001)
slope = (length(fine + 1e-4 * field(fine)) - length(fine - 1e-4 * field(fine))) / 2e-4
d, e = np.diff(fine, axis=0), np.diff(field(fine), axis=0)
assert math.isclose(slope, ((d * e).sum(axis=1) / np.linalg.norm(d, axis=1)).sum(), rel_tol=1e-5)
assert slope > 0
ALT = ("(a) A flat arc and above it a dashed arc with a higher bump. Arrows lead from points of the first arc to points of the "
       "second. The ends of both arcs are the same. (b) A circle. At six points a long arrow points to the center and a short "
       "gray arrow points outward. (c) A slanted segment from a to b. At each end an arrow continues the segment to the outside.")


@figure("n20-vrfd-variation", size=(FULL * 0.95, 1.8), panels=3, share=False, ratios=(1.25, 1, 0.9), alt=ALT)
def draw(a, b, c):
    p = arc(93)
    a.path(p, color="accent", width=1.4)
    a.path(p + T * field(p), color="accent", width=1.1, dash="dashed")
    for x in np.linspace(-0.6, 0.6, 7):
        q = np.array([x, 0.3 - 0.3 * x * x])
        a.vector(q, T * field(q), color="ink", width=0.7)
    a.label((-0.95, 0.3 - 0.3 * 0.95 ** 2), "M", pos="below right", color="accent", gap=3)
    a.label((0.5, 0.95), r"\varphi_t(M)", pos="right", color="accent")
    a.label((0, 0.3), "tX", pos="below", gap=4)
    b.circle((0, 0), 1, color="accent", width=1.4)
    for k in range(6):
        u = np.array([math.cos(math.radians(30 + 60 * k)), math.sin(math.radians(30 + 60 * k))])
        b.vector(u, -0.62 * u, color="ink", width=0.9)
        b.vector(u, 0.32 * u, color="muted", width=0.9)
    b.label((-0.09, 0.62), r"\vec H", pos="right", gap=2)
    b.point((0, 0))
    b.label((1.12, 0.65), "X", pos="below right", color="muted", gap=3)
    s, t = np.array([-0.55, -0.3]), np.array([0.55, 0.3])
    v = (t - s) / np.linalg.norm(t - s)
    c.segment(s, t, color="accent", width=1.4)
    c.vector(s, -0.45 * v, color="ink", width=0.9)
    c.vector(t, 0.45 * v, color="ink", width=0.9)
    c.point(s, "a", pos="below right")
    c.point(t, "b", pos="above left")
    c.label(s - 0.45 * v, r"-\tau", pos="above", gap=4)
    c.label(t + 0.45 * v, r"\tau", pos="below", gap=4)
