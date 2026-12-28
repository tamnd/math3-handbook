"""N24, Chapter 12, fig:nyst-near. The error of the potential inside the ellipse with 32 equal steps, as a map.

The curve is (2 cos t, sin t), the data are e^(x_1) cos x_2, and the solution is the same function inside. The density is
the solution of (K - 1/2) phi = f with 32 nodes. The cells have the side 1/30, and the error is taken at the
center, or at the corner nearest to the middle if the center lies outside.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

N = 32
_t = 2 * math.pi * np.arange(N) / N
_k = -1 / (math.pi * (5 - 3 * np.cos(np.add.outer(_t, _t))))
PHI = np.linalg.solve(_k * 2 * math.pi / N - np.eye(N) / 2, np.exp(2 * np.cos(_t)) * np.cos(np.sin(_t)))


def error(x, y):
    dx, dy = x - 2 * np.cos(_t), y - np.sin(_t)
    u = PHI @ ((dx * np.cos(_t) + dy * 2 * np.sin(_t)) / (dx ** 2 + dy ** 2)) / N
    return abs(u - math.exp(x) * math.cos(y))


def ring(s, n=160):
    """The curve gamma(t + i s) as complex numbers: an ellipse with the same foci."""
    w = np.exp(1j * (2 * math.pi * np.arange(n) / n + 1j * s))
    z = 1.5 * w + 0.5 / w
    return [(float(v.real), float(v.imag)) for v in z]


assert abs(error(0.5, 0.3) / 3.8e-6 - 1) < 0.02
H = 1 / 30
STEPS = (1e-1, 1e-3, 1e-5, 1e-7)
SHADE = (0.1, 0.4, 0.65, 0.85)


def level(e):
    return next((k for k, s in enumerate(STEPS) if e > s), len(STEPS))


ROWS = []
for _j in range(-30, 30):
    _row = []
    for _i in range(-60, 60):
        _x, _y = (_i + 0.5) * H, (_j + 0.5) * H
        if _x * _x / 4 + _y * _y >= 1:
            _x, _y = (_i + (_i < 0)) * H, (_j + (_j < 0)) * H
        if _x * _x / 4 + _y * _y < 1:
            _row.append((_i, level(error(_x, _y))))
    ROWS.append((_j, _row))
_seen = {k for _, r in ROWS for _, k in r}
assert _seen == {0, 1, 2, 3, 4}, _seen
# the mean of the logarithm of the error on each ring falls with the width
_m = [np.mean([math.log10(error(*p)) for p in ring(s)]) for s in (0.1, 0.25, 0.4)]
assert _m[0] > _m[1] > _m[2]

ALT = ("An ellipse filled with small cells in shades of one colour. The darkest cells lie at the curve, most of them near "
       "the right end. The shades become lighter in rings towards the middle, and the lightest cells lie around the segment between the foci. "
       "Three dashed ellipses follow the rings. A cross near the right end lies between the outer dashed ellipse and the "
       "curve, close to the dashed one.")


@figure("n24-nyst-near", size=(FULL * 0.8, 2.3), alt=ALT)
def near(c):
    for j, row in ROWS:
        k = 0
        while k < len(row):
            m = k
            while m + 1 < len(row) and row[m + 1][1] == row[k][1]:
                m += 1
            lev = row[k][1]
            if lev < len(SHADE):
                x0, x1, y0 = row[k][0] * H, (row[m][0] + 1) * H, j * H
                c.polygon([(x0, y0), (x1, y0), (x1, y0 + 1.05 * H), (x0, y0 + 1.05 * H)], fill=tint("accent", SHADE[lev]), color=None)
            k = m + 1
    for s in (1, -1):
        half = [(2 * math.cos(math.pi * i / 90), s * math.sin(math.pi * i / 90)) for i in range(91)]
        c.polygon(half + [(-2.08, 0), (-2.08, 1.08 * s), (2.08, 1.08 * s), (2.08, 0)], fill="white", color=None)
    c.path(ring(0), color="ink", width=1.1, closed=True)
    for s in (0.1, 0.25, 0.4):
        c.path(ring(s), color="ink", width=0.6, dash="dashed", closed=True)
    for d in (1, -1):
        c.segment((1.9 - 0.05, -0.05 * d), (1.9 + 0.05, 0.05 * d), color="ink", width=1.0)
