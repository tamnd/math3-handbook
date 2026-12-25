"""G6, Chapter 9, fig:unfm-poisson. The Poisson modification u_B of u = |x| in the unit disc B.

In B the function u_B is the Poisson integral of |cos(theta)|, the real part of (2/pi)(z + 1/z) arctan z. The program
checks this against the Fourier series 2/pi + (4/pi) sum (-1)^(k+1) r^(2k) cos(2k theta)/(4k^2 - 1), against the boundary
values, against the value 2/pi at the centre, and checks u_B >= u.
(a) u_B on the real axis from -1.6 to 1.6 (solid), and u inside B (dashed).
(b) The level lines u_B = c for c = 0.2, 0.4, 2/pi, 0.8, 1.2 in the window |x| <= 1.6, |y| <= 1.3. On each horizontal line the
program solves u_B(x, y) = c for x >= 0 by bisection and checks that u_B increases with x there.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def ub(x, y):
    z = complex(x, y)
    if abs(z) >= 1:
        return abs(x)
    if abs(z) < 1e-6:
        return 2 / math.pi
    return (2 / math.pi * (z + 1 / z) * cmath.atan(z)).real


def series(x, y, n=400):
    r, t = math.hypot(x, y), math.atan2(y, x)
    return 2 / math.pi + 4 / math.pi * sum((-1) ** (k + 1) * r ** (2 * k) * math.cos(2 * k * t) / (4 * k * k - 1)
                                           for k in range(1, n))


for x, y in ((0.3, 0.2), (-0.5, 0.7), (0.0, 0.8), (0.9, 0.1), (0.1, -0.95)):
    assert abs(ub(x, y) - series(x, y)) < 1e-6
    assert ub(x, y) > abs(x)
for t in np.linspace(0.05, 6.2, 60):
    assert abs(ub(0.99999 * math.cos(t), 0.99999 * math.sin(t)) - abs(math.cos(t))) < 1e-3
assert abs(ub(1e-3, 0) - 2 / math.pi) < 1e-5

XM, YM = 1.6, 1.3
LEVELS = [0.2, 0.4, 2 / math.pi, 0.8, 1.2]


def right(c, y):
    """The x >= 0 with u_B(x, y) = c, or None when u_B > c on the whole line."""
    if ub(0, y) > c + 1e-12:
        return None
    lo, hi = 0.0, XM
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ub(m, y) < c else (lo, m)
    return hi


for y in np.linspace(0, 1.2, 25):
    v = [ub(x, y) for x in np.linspace(0, XM, 200)]
    assert all(q >= p - 1e-9 for p, q in zip(v, v[1:]))


def level(c):
    """The level line in x >= 0, y >= 0 as points from its lowest point up to y = YM."""
    if ub(0, 0) <= c:
        y0 = 0.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if ub(0, m) > c else (lo, m)
        y0 = hi
    ys = y0 + (YM - y0) * np.linspace(0, 1, 260) ** 2
    pts = [(right(c, y) if k else (0.0 if y0 else right(c, 0.0)), y) for k, y in enumerate(ys)]
    return pts


ALT = ("Two panels. (a) A graph over the real axis. The solid curve is a rounded bowl between -1 and 1, with the "
       "value 2 over pi at 0, and goes on as the lines of the absolute value outside. The dashed lines of the "
       "absolute value reach down to 0. (b) The unit circle with level lines. Outside the circle they are vertical. "
       "Inside, the lines with small values bend to the vertical axis and join there. One pair of lines crosses at "
       "the centre, and the lines with large values bend a little inwards.")


@figure("g6-unfm-poisson", size=(FULL * 0.95, 1.95), panels=2, share=False, alt=ALT)
def plot(a, b):
    a.axes(-1.6, 1.6, 0, 1.6, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[], over=0.18)
    xs = np.linspace(-1.6, 1.6, 321)
    a.curve([(x, ub(x, 0)) for x in xs], color="series1")
    a.path([(-1, 1), (0, 0), (1, 1)], color="series2", width=1.0, dash="dashed")
    a.point((0, 2 / math.pi), r=1.6)
    a.label((0, 2 / math.pi), r"\tfrac{2}{\pi}", pos="above right", size="footnotesize")
    a.label((-1.36, 1.36), "u_B", pos="above right", size="footnotesize", color="series1")
    a.label((-0.42, 0.42), "u", pos="below left", size="footnotesize", color="series2")
    b.view(-XM, XM, -YM, YM)
    b.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="muted", k=0.88)
    b.circle((0, 0), 1, color="ink", width=0.8)
    for c in LEVELS:
        q = np.array(level(c))
        if q[0, 1] == 0:
            half = np.concatenate([q[::-1] * [1, -1], q[1:]])
            parts = [half, half * [-1, 1]]
        else:
            top = np.concatenate([q[::-1] * [-1, 1], q[1:]])
            parts = [top, top * [1, -1]]
        for p in parts:
            b.path(p, color="series1", width=0.8)
    b.label((0, -0.45), "B", pos="center", size="footnotesize")
