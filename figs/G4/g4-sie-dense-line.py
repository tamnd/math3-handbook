"""G4, Chapter 3, fig:sie-dense-line.

Three panels. The curve gamma(t) = (t, sqrt(2) t) mod 1 on the torus R^2 / Z^2, drawn in the unit square with
opposite sides glued, for t in [0, 3], [0, 10] and [0, 40]. The image of gamma(t) = (e^{2 pi i t}, e^{2 pi i sqrt 2 t})
on S^1 x S^1 is the same picture. As t grows, the pieces fill the square more and more densely.

The program checks the density: for t in [0, 40] each of the 100 cells of a 10 x 10 grid meets the curve, and for
t in [0, 3] some cell does not. The drawn pieces are the exact segments between the times where t or sqrt(2) t
is an integer; the program checks that they lie in the square and have the slope sqrt(2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)


def samples(t1):
    return [np.array([t % 1.0, (R2 * t) % 1.0]) for t in np.linspace(0, t1, int(400 * t1) + 2)]


def cells(t1):
    return {(int(p[0] * 10), int(p[1] * 10)) for p in samples(t1)}


assert len(cells(40)) == 100 and len(cells(3)) < 100


def segments(t1):
    """The exact pieces of the line for t in [0, t1]: one segment between two times where t or R2 t is an
    integer."""
    ts = sorted({0.0, float(t1)} | {float(k) for k in range(1, t1)}
                | {k / R2 for k in range(1, int(R2 * t1) + 1) if k / R2 < t1})
    out = []
    for s0, s1 in zip(ts[:-1], ts[1:]):
        m = (s0 + s1) / 2
        x0, y0 = math.floor(m), math.floor(R2 * m)
        out.append([(s0 - x0, R2 * s0 - y0), (s1 - x0, R2 * s1 - y0)])
    return out


for t1 in (3, 10, 40):
    for (x0, y0), (x1, y1) in segments(t1):
        assert all(-1e-9 <= c <= 1 + 1e-9 for c in (x0, y0, x1, y1))
        assert abs((y1 - y0) - R2 * (x1 - x0)) < 1e-9


ALT = ("Three unit squares in a row. Each contains parallel segments of one slope, the pieces of one line wound "
       "around the torus. The first square has a few segments, the second more, and the third so many that they "
       "almost fill it.")


@figure("g4-sie-dense-line", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def dense_line(a, b, c):
    for p, t1, w in ((a, 3, 0.8), (b, 10, 0.6), (c, 40, 0.35)):
        p.view(-0.05, 1.05, -0.05, 1.05)
        p.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5, closed=True)
        for r in segments(t1):
            p.path(r, color="series1", width=w)
        p.point((0, 0))
