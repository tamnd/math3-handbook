"""D2, Chapter 11, fig:acf-saddle-surface. The surface |e^z/z^6| near its saddle point z = 6.

The method: the program samples min(|e^z/z^6|, 0.02) over 3 <= Re z <= 9 and -4 <= Im z <= 4 and draws the grid cells
as white quadrilaterals from back to front. It draws the arc of the circle |z| = 6 inside the window on the surface,
coloured, the real axis on the surface, dashed, and the saddle point. It checks that along the real axis the height has its minimum at 6 and along the
circle its maximum at 6, that the derivative of e^z/z^6 vanishes at 6, and that the cut at 0.02 only touches the
corner near z = 3.
"""

import cmath
import math

from mhb.figlib import WIDE, figure, style

X0, X1, Y0, Y1 = 3.0, 9.0, -4.0, 4.0
NX, NY = 30, 40
CAP = 0.02
UP = 200.0  # height units per unit of |f|


def f(z):
    return abs(cmath.exp(z) / z ** 6)


def h(x, y):
    return min(CAP, f(complex(x, y)))


xs = [X0 + (X1 - X0) * i / 600 for i in range(601)]
assert abs(min(xs, key=lambda x: f(complex(x, 0))) - 6) < 0.011
ts = [-0.7 + 1.4 * i / 700 for i in range(701)]
assert abs(max(ts, key=lambda t: f(6 * cmath.exp(1j * t)))) < 0.003
assert abs((cmath.exp(6) / 6 ** 6) * (1 - 6 / 6)) < 1e-15
assert f(3) > CAP and f(complex(3.5, 0)) < CAP and f(complex(3, 1.5)) < CAP and f(9) < CAP

XS = [X0 + (X1 - X0) * i / NX for i in range(NX + 1)]
YS = [Y0 + (Y1 - Y0) * j / NY for j in range(NY + 1)]
H = [[UP * h(x, y) for y in YS] for x in XS]
TMAX = math.asin(4 / 6)
ARC = [6 * cmath.exp(1j * (-TMAX + 2 * TMAX * k / 80)) for k in range(81)]

ALT = ("A surface over a rectangle of the complex plane, with the real part from 3 to 9 going across and the "
       "imaginary part from -4 to 4 going back. A dashed curve on the surface follows the real axis: it is high "
       "at the real part 3, falls to its lowest point at z = 6, marked by a coloured dot, and rises again toward 9. "
       "Away from the real axis the surface is low on both sides, so near z = 6 it has the shape of a saddle or a "
       "mountain pass. A coloured curve, the circle of radius 6, crosses the "
       "pass: it climbs from both sides to its highest point at z = 6.")


@figure("d2-acf-saddle-surface", size=(WIDE, 2.6), view=(-78, 32), alt=ALT)
def surface(c):
    cells = []
    for i in range(NX):
        for j in range(NY):
            pts = [(XS[a], YS[b], H[a][b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            cx, cy = (XS[i] + XS[i + 1]) / 2, (YS[j] + YS[j + 1]) / 2
            cells.append((float(c.camera.depth((cx, cy, sum(p[2] for p in pts) / 4))), pts))
    for _, pts in sorted(cells, key=lambda t: t[0]):
        c.polygon(pts, fill="white", color="muted", width=style.GRID)
    c.polyline([(z.real, z.imag, UP * h(z.real, z.imag)) for z in ARC], color="series1", width=style.CURVE)
    c.point((6, 0, UP * f(6)), color="series1", r=2.2)
    z = ARC[0]
    c.label((z.real, z.imag, UP * h(z.real, z.imag)), r"\lvert z \rvert = 6", pos="below", size="footnotesize",
            color="series1")
    c.label((6, 0, UP * f(6)), r"z = 6", pos="below right", size="footnotesize", color="series1",
            halo=True)
    c.polyline([(x, 0, UP * h(x, 0)) for x in XS], color="ink", width=style.VECTOR, dash="dashed")
    c.label((X1, 0, UP * h(X1, 0)), r"\operatorname{Re} z", pos="right", size="footnotesize")
