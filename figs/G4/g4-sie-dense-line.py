"""G4, Chapter 3, fig:sie-dense-line.

Three panels. The curve gamma(t) = (t, sqrt(2) t) mod 1 on the torus R^2 / Z^2, drawn in the unit square with
opposite sides glued, for t in [0, 3], [0, 10] and [0, 40]. The image of gamma(t) = (e^{2 pi i t}, e^{2 pi i sqrt 2 t})
on S^1 x S^1 is the same picture. As t grows, the pieces fill the square more and more densely.

The program checks the density: for t in [0, 40] each of the 100 cells of a 10 x 10 grid meets the curve, and for
t in [0, 3] some cell does not.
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


def pieces(t1):
    out, run, prev = [], [], None
    for p in samples(t1):
        if prev is not None and np.linalg.norm(p - prev) > 0.5:
            out.append(run)
            run = []
        run.append(p)
        prev = p
    out.append(run)
    return [r for r in out if len(r) > 1]


ALT = ("Three unit squares in a row. Each contains parallel segments of one slope, the pieces of one line wound "
       "around the torus. The first square has a few segments, the second more, and the third so many that they "
       "almost fill it.")


@figure("g4-sie-dense-line", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def dense_line(a, b, c):
    for p, t1, w in ((a, 3, 0.8), (b, 10, 0.6), (c, 40, 0.35)):
        p.view(-0.05, 1.05, -0.05, 1.05)
        p.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5, closed=True)
        for r in pieces(t1):
            p.path(r, color="series1", width=w)
        p.point((0, 0))
