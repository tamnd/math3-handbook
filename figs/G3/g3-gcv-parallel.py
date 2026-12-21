"""G3, Chapter 6, fig:gcv-parallel.

The ellipse (a cos s, b sin s) with a = 2 and b = 1.4 (thick), its parallel curves alpha + t n at the distances
t = -0.5, 0.5 and 1.7 along the inward unit normal n (thin), and its focal set, the evolute
((a^2 - b^2)/a cos^3 s, -(a^2 - b^2)/b sin^3 s) (dashed), the curve of its centres of curvature. The radius of
curvature runs from b^2/a = 0.98 to a^2/b = 2.86. The parallel curve at t = 0.5 is smooth; the one at t = 1.7
has four cusps on the evolute, at the points where t equals the radius of curvature. This is the
plane picture of prop:gcv-parallel: the factor 1 - t k vanishes on the focal set.

The method: the program checks that the cusps of the curve at t = 1.7, where the speed |alpha' + t n'| = |1 - t
kappa| |alpha'| vanishes, lie on the evolute, and that each point of the parallel curves is at distance |t| from
the ellipse (by a dense sampling of the ellipse).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B = 2.0, 1.4
S = np.linspace(0, 2 * math.pi, 721)


def point(s):
    return np.array([A * math.cos(s), B * math.sin(s)])


def normal(s):
    n = -np.array([B * math.cos(s), A * math.sin(s)])
    return n / np.linalg.norm(n)


def kappa(s):
    return A * B / (A * A * math.sin(s) ** 2 + B * B * math.cos(s) ** 2) ** 1.5


def evolute(s):
    return np.array([(A * A - B * B) / A * math.cos(s) ** 3, -(A * A - B * B) / B * math.sin(s) ** 3])


def parallel(t):
    return [point(s) + t * normal(s) for s in S]


# the centre of curvature is alpha + n / kappa
for s in np.linspace(0, 6, 13):
    assert np.linalg.norm(point(s) + normal(s) / kappa(s) - evolute(s)) < 1e-12
# the cusps at t = 1.7: 1 - t kappa(s) = 0 has four roots, found by bisection, and they lie on the evolute
roots = []
for s0, s1 in zip(S[:-1], S[1:]):
    f0, f1 = 1 - 1.7 * kappa(s0), 1 - 1.7 * kappa(s1)
    if f0 * f1 < 0:
        for _ in range(60):
            m = (s0 + s1) / 2
            if (1 - 1.7 * kappa(m)) * f0 > 0:
                s0 = m
            else:
                s1 = m
        roots.append(s0)
assert len(roots) == 4
for r in roots:
    assert np.linalg.norm(point(r) + 1.7 * normal(r) - evolute(r)) < 1e-9
DENSE = np.array([point(s) for s in np.linspace(0, 2 * math.pi, 20001)])
for t in (-0.5, 0.5):
    for q in parallel(t)[::30]:
        assert abs(np.min(np.linalg.norm(DENSE - q, axis=1)) - abs(t)) < 1e-4
ALT = ("An ellipse drawn thick, with a larger oval around it and a smaller oval inside it at a fixed distance, and a "
       "dashed star-shaped curve with four pointed tips inside, the evolute. A third parallel curve, further in, is a "
       "small square with curved sides whose four sharp corners lie on the dashed star.")


@figure("g3-gcv-parallel", size=(FULL * 0.62, 2.6), alt=ALT)
def par(c):
    c.path([tuple(p) for p in parallel(0)], color="ink", width=1.1)
    for t in (-0.5, 0.5, 1.7):
        c.path([tuple(p) for p in parallel(t)], color="accent", width=0.7)
    c.path([tuple(evolute(s)) for s in S], color="muted", width=0.6, dash="dashed")
    c.label(tuple(parallel(-0.5)[90]), "t = -0.5", pos="above right", size="footnotesize")
    c.label(tuple(point(math.pi / 2 + 0.6)), "t = 0", pos="above left", size="footnotesize")
    c.label(tuple(parallel(0.5)[200]), "t = 0.5", pos="below", size="footnotesize", halo=True)
    c.label(tuple(parallel(1.7)[180]), "t = 1.7", pos="below", size="footnotesize")
