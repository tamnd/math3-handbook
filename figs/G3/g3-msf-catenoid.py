"""G3, Chapter 11, fig:msf-catenoid.

Left: the catenoid r = cosh z for |z| <= 1.2 as a surface of revolution, with meridians and parallels. Right: the
profiles r = a cosh(z/a), |z| <= c, of the catenoids through the rings r = 1 at the heights z = +-c, for c = 0.5 (two
catenoids), c = c* (one) and c = 0.9 (none, only the rings are drawn).

The method: with t = c/a the condition a cosh(c/a) = 1 is t / cosh t = c (eq:msf-rings). The program finds the
maximum c* of t / cosh t by bisection on its derivative, 1 - t tanh t, and the two roots for c = 0.5 by bisection on
each side of t*. It checks c* = 0.662743, the values a = 0.848338 and 0.235095 of the test of examples/G3/minimal,
and that 0.9 > c*, so that no catenoid exists there. It also checks H = 0 on the catenoid at a few points.
"""

import math

import numpy as np

from g3kit import Scene, grid
from msfkit import mean_curvature
from mhb.figlib import FULL, figure


def bisect(f, lo, hi, n=200):
    for _ in range(n):
        mid = (lo + hi) / 2
        if (f(lo) > 0) == (f(mid) > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


TSTAR = bisect(lambda t: 1 - t * math.tanh(t), 0.5, 2.0)
CSTAR = TSTAR / math.cosh(TSTAR)
ASTAR = CSTAR / TSTAR
assert abs(CSTAR - 0.662743) < 5e-7
C = 0.5
T1 = bisect(lambda t: t / math.cosh(t) - C, 1e-9, TSTAR)
T2 = bisect(lambda t: t / math.cosh(t) - C, TSTAR, 10.0)
A_WIDE, A_NARROW = C / T1, C / T2
assert abs(A_WIDE - 0.848338) < 5e-7 and abs(A_NARROW - 0.235095) < 5e-7
assert 0.9 > CSTAR


def cat(u, v):
    return np.array([math.cosh(v) * math.cos(u), math.cosh(v) * math.sin(u), v])


for u, v in ((0.3, -1.0), (2.0, 0.4), (4.5, 1.1)):
    assert abs(mean_curvature(cat, u, v)) < 1e-5


def profile(a, c):
    return [(a * math.cosh(z / a), z) for z in np.linspace(-c, c, 81)]


ALT = ("Two panels. Left: a waisted tube around a vertical axis, the catenoid, with vertical and horizontal curves "
       "on it. Right: a plane with a vertical axis and dots at distance 1 from it for three pairs of rings, one ring "
       "of each pair above the horizontal axis and one below. For the closest pair, at heights 0.5 and -0.5, two "
       "curves join the dots, one bending a little toward the axis and one bending close to it. A dashed curve joins "
       "the next pair, at heights c* and -c*, and the pair farthest apart, at 0.9 and -0.9, has no curve.")


@figure("g3-msf-catenoid", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.2), view=(-60, 15), alt=ALT)
def catenoid(a, b):
    s = Scene(a)
    s.surface(grid(cat, 0, 2 * math.pi, -1.2, 1.2, 48, 16), color="accent", edge="accent", width=0.04,
              k=(0.2, 0.85))
    eye = s.cam.eye

    def front(pts):
        for p, q in zip(pts[:-1], pts[1:]):
            m = (p + q) / 2
            n = np.array([m[0], m[1], -math.sinh(m[2]) * math.cosh(m[2])])
            if n @ eye > 0:
                s.curve([p, q], color="ink", width=0.5, bias=0.12)

    for k in range(8):
        u = k * math.pi / 4
        front([cat(u, v) for v in np.linspace(-1.2, 1.2, 41)])
    for v in (-1.2, -0.6, 0, 0.6, 1.2):
        front([cat(u, v) for u in np.linspace(0, 2 * math.pi, 97)])
    s.curve([cat(u, 1.2) for u in np.linspace(0, 2 * math.pi, 97)], color="ink", width=0.5, bias=0.12)
    s.draw()
    b.aspect = "equal"
    b.axes(0, 1.35, -1.05, 1.05, xlabel="r", ylabel="z", xticks=[1], yticks=[-0.9, -0.5, 0.5, 0.9],
           yticklabels=["$-0.9$", "$-0.5$", "$0.5$", "$0.9$"])
    b.path(profile(A_WIDE, C), color="accent", width=1.1)
    b.path(profile(A_NARROW, C), color="accent", width=1.1)
    b.path(profile(ASTAR, CSTAR), color="ink", width=0.9, dash="dashed")
    for c, col in ((C, "accent"), (CSTAR, "ink"), (0.9, "muted")):
        b.point((1, c), color=col)
        b.point((1, -c), color=col)
    b.label((1, CSTAR), "$c = c^*$", pos="right", size="footnotesize")
    b.label((1, 0.9), "$c = 0.9$", pos="right", size="footnotesize")
    b.label((1, C), "$c = 0.5$", pos="right", size="footnotesize")
