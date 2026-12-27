"""N24, Chapter 11, fig:gkrn-column. The path of the direction of a first column (rho z, eps) to the pole (0, 1).

A point (x, y, eps) of the sphere stands for the unit vector (x + iy, eps) of C^2 with a real second entry. The curves are
normalized: ((1 - s) u(z) + s w)/|(1 - s) u(z) + s w| with w = (0, 1), as in Step 6 of the proof. The program checks that
all curves are on the sphere, that the denominator stays away from 0, and that the last curve is one point.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = 2 * math.pi * np.arange(181) / 180
E0 = 0.12
U = np.stack([math.sqrt(1 - E0 ** 2) * np.cos(T), math.sqrt(1 - E0 ** 2) * np.sin(T), np.full_like(T, E0)])
W = np.array([[0.0], [0.0], [1.0]])
S = (0, 0.3, 0.5, 0.7, 0.85, 1)
CURVES = []
for _s in S:
    v = (1 - _s) * U + _s * W
    n = np.sqrt((v ** 2).sum(axis=0))
    assert n.min() > 0.7
    CURVES.append(v / n)
    assert np.allclose((CURVES[-1] ** 2).sum(axis=0), 1)
assert np.allclose(CURVES[-1], W)
TILT = math.radians(22)


def view(p):
    """The parallel projection from the direction with the elevation TILT; the third number is the depth."""
    x, y, e = p
    return x, e * math.cos(TILT) + y * math.sin(TILT), -y * math.cos(TILT) + e * math.sin(TILT)


ALT = ("A sphere with a curve a little above its equator, which goes once around. Further closed curves lie higher and become "
       "smaller. The last one is the point at the top, marked w = (0, 1). The part of each curve behind the sphere is dashed.")


@figure("n24-gkrn-column", size=(FULL * 0.62, 2.6), alt=ALT)
def sphere(c):
    c.circle((0, 0), 1, color="muted", width=0.8)
    for i, m in enumerate(CURVES[:-1]):
        x, h, d = view(m)
        color, width = ("series1", 1.3) if i == 0 else ("series2", 0.8)
        run = [0]
        for j in range(1, len(x)):                             # pieces in front and behind
            run.append(j)
            if j == len(x) - 1 or (d[j] >= 0) != (d[j - 1] >= 0):
                front = d[run[len(run) // 2]] >= 0
                c.polyline([(x[q], h[q]) for q in run], color=color, width=width, dash="solid" if front else "dashed")
                run = [j]
    x, h, _ = view(W)
    c.point((float(x[0]), float(h[0])), color="ink", r=2.0)
    c.label((float(x[0]), float(h[0])), "w = (0, 1)", pos="above", size="footnotesize", gap=9)
    x, h, _ = view(CURVES[0])
    c.label((float(x[0]), float(h[0])), r"(\varrho z, \varepsilon)", pos="right", size="footnotesize", gap=4, color="series1")
    for s0, s1 in ((0.05, 0.27),):
        p, q = ([(1 - s) * U[:, 135 + 12] + s * W[:, 0] for s in (s0, s1)])
        p, q = (view(v / np.linalg.norm(v)) for v in (p, q))
        c.arrow((p[0], p[1]), (q[0], q[1]), color="ink", width=0.8)
