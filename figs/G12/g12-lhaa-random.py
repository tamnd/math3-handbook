"""G12, Chapter 5, fig:lhaa-random.

500 random rotations of each of two laws as points t n in the ball of radius pi, projected along the second axis. (a) The
axis n is uniform on the sphere and the angle t is uniform on [0, pi]. (b) Haar measure, from random unit quaternions.

The program checks the angle of each quaternion against the trace of its matrix and compares the share of the angles up
to 60 degrees in 200000 samples with 1/3 and with (t - sin t)/pi.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(12)


def axis_angle(n):
    x = rng.standard_normal((n, 3))
    return x / np.linalg.norm(x, axis=1)[:, None] * rng.uniform(0, math.pi, n)[:, None]


def haar(n):
    q = rng.standard_normal((n, 4))
    q /= np.linalg.norm(q, axis=1)[:, None]
    q[q[:, 0] < 0] *= -1
    s = np.linalg.norm(q[:, 1:], axis=1)
    t = 2 * np.arctan2(s, q[:, 0])
    assert np.allclose(4 * q[:, 0] ** 2 - 1, 1 + 2 * np.cos(t))
    return q[:, 1:] / s[:, None] * t[:, None]


F, H = axis_angle(500), haar(500)
L = math.pi / 3
for law, want in ((axis_angle, 1 / 3), (haar, (L - math.sin(L)) / math.pi)):
    x = np.linalg.norm(law(200000), axis=1)
    assert x.max() <= math.pi + 1e-9 and abs((x <= L).mean() - want) < 0.006
ALT = ("Two disks with 500 dots each. In the first one the dots crowd at the center. In the second one they fill the disk "
       "much more evenly.")


@figure("g12-lhaa-random", size=(FULL, 2.6), panels=2, alt=ALT)
def picture(l, r):
    for c, pts in ((l, F), (r, H)):
        c.circle((0, 0), math.pi, color="ink", width=1.0)
        for p in pts:
            c.point((p[0], p[2]), color="accent", r=0.75)
        c.label((math.pi * math.cos(0.75), math.pi * math.sin(0.75)), r"\theta = \pi", pos="above right", gap=2,
                size="footnotesize")
    l.caption, r.caption = "uniform axis and angle", "Haar measure"
