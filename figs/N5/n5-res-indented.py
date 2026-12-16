"""N5, Chapter 6, fig:res-indented.

The indented contour for e^{iz}/z with eps = 0.3 and R = 2: the segment [-R, -eps], the small half circle above 0 run
clockwise, the segment [eps, R] and the large half circle S_R. The pole 0 lies outside the closed curve, which bounds
a half annulus.

The method: the program builds the closed curve as a polygon, checks that its index is 0 at the pole 0 and 1 at the
point i of the half annulus, and checks that the integral of e^{iz}/z along it is close to 0.
"""

import cmath
import math

from mhb.figlib import FULL, figure

EPS, R = 0.3, 2.0


def contour(m=4000):
    pts = [complex(-R + (R - EPS) * k / m, 0) for k in range(m)]
    pts += [EPS * cmath.exp(1j * math.pi * (1 - k / m)) for k in range(m)]
    pts += [complex(EPS + (R - EPS) * k / m, 0) for k in range(m)]
    pts += [R * cmath.exp(1j * math.pi * k / m) for k in range(m)]
    return pts


P = contour()


def index(a):
    n = len(P)
    return sum(cmath.phase((P[(k + 1) % n] - a) / (P[k] - a)) for k in range(n)) / (2 * math.pi)


assert abs(index(0)) < 1e-9 and abs(index(1j) - 1) < 1e-9
n = len(P)
integral = sum(cmath.exp(1j * (P[k] + P[(k + 1) % n]) / 2) / ((P[k] + P[(k + 1) % n]) / 2) * (P[(k + 1) % n] - P[k])
               for k in range(n))
assert abs(integral) < 1e-5

ALT = ("A half annulus above the real axis, shaded, between a small half circle of radius 0.3 and a large half circle "
       "of radius 2, both centred at 0. Arrows show the direction: right along the axis, clockwise over the small half "
       "circle, right again, and counterclockwise along the large half circle. A hollow point marks the pole 0.")


@figure("n5-res-indented", size=(FULL * 0.6, 1.75), aspect="equal", alt=ALT)
def indented(c):
    c.view(-2.6, 2.7, -0.45, 2.4)
    c.axes(-2.4, 2.4, 0, 2.2, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, 2],
           yticks=[], zero="")
    pts = [(z.real, z.imag) for z in P[::20]]
    c.region(pts, color="accent", k=0.85)
    c.curve(pts + [pts[0]], color="accent")
    c.arrow((-1.4, 0), (-1.0, 0), color="accent")
    c.arrow((1.0, 0), (1.4, 0), color="accent")
    c.arrow((EPS * math.cos(2.0), EPS * math.sin(2.0)), (EPS * math.cos(1.4), EPS * math.sin(1.4)), color="accent")
    c.arrow((R * math.cos(1.0), R * math.sin(1.0)), (R * math.cos(1.2), R * math.sin(1.2)), color="accent")
    c.point((0, 0), hollow=True)
    c.label((0, 0), "0", pos="below", size="footnotesize")
    c.label((EPS, 0), r"\varepsilon", pos="below", size="footnotesize")
    c.label((-EPS, 0), r"-\varepsilon", pos="below", size="footnotesize")
    c.label((-1.45, 1.45), "S_R", pos="above left", size="footnotesize")
