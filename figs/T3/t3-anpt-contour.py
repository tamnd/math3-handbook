import cmath
from math import asin, cos, exp, pi, sin

from mhb.figlib import FULL, figure

R, D = 1.0, 0.3
PHI = asin(D / R)                                # the angle of the two small arcs


def path(n=4000):
    """The points of the contour: the right half circle, a small arc, the vertical segment, the other small arc."""
    a = [R * cmath.exp(1j * (-pi / 2 + pi * k / n)) for k in range(n)]
    b = [R * cmath.exp(1j * (pi / 2 + PHI * k / n)) for k in range(n)]
    h = R * cos(PHI)
    s = [complex(-D, h - 2 * h * k / n) for k in range(n)]
    e = [R * cmath.exp(1j * (3 * pi / 2 - PHI + PHI * k / n)) for k in range(n + 1)]
    return a + b + s + e


# The identity on the circle, and Cauchy's formula for f(t) = exp(-t/2) with g(z) = 1/(z + 1/2).
for k in range(1, 40):
    z = R * cmath.exp(1j * (-pi / 2 + pi * k / 40))
    assert abs((1 + z * z / R ** 2) / z - 2 * z.real / R ** 2) < 1e-12
Tt = 3.0
F = lambda z: cmath.exp(-(z + 0.5) * Tt) / (z + 0.5) * cmath.exp(z * Tt) * (1 + z * z / R ** 2) / z   # noqa: E731
pts = path()
val = sum((F(p) + F(q)) / 2 * (q - p) for p, q in zip(pts, pts[1:])) / (2j * pi)
assert abs(val - exp(-Tt / 2) * 2) < 1e-6         # g(0) - g_T(0)
ALT = ("A closed contour around the point 0. On the right of the imaginary axis it is the half circle of radius R from "
       "minus iR to iR. On the left it follows the circle for a short way, and then the vertical line with the real part "
       "minus delta. The rest of the left half circle is dashed. A lighter region contains the contour and reaches a "
       "little to the left of the axis.")


@figure("t3-anpt-contour", size=(FULL * 0.6, 3.0), aspect="equal", alt=ALT)
def contour(c):
    edge = [(-0.48 - 0.07 * sin(3 * y) + 0.05 * sin(7 * y), y) for y in [-1.3 + 0.05 * k for k in range(53)]]
    c.region(edge + [(1.5, 1.3), (1.5, -1.3)], k=0.88)
    c.curve(edge, color="muted", dash="dotted", width=0.8)
    c.axes(-1.25, 1.5, -1.3, 1.3, xlabel="", ylabel="", xticks=(), yticks=(), over=0.1, zero="")
    c.arc((0, 0), R, -90, 90, color="accent", width=1.4)
    d = PHI * 180 / pi
    c.arc((0, 0), R, 90, 90 + d, color="ink", width=1.4)
    c.arc((0, 0), R, 270 - d, 270, color="ink", width=1.4)
    h = R * cos(PHI)
    c.segment((-D, h), (-D, -h), color="ink", width=1.4)
    c.arc((0, 0), R, 90, 270, color="ink", dash="dashed", width=0.8)
    c.point((0, 0), "0", pos="below right")
    c.point((0, R), "iR", pos="above right")
    c.point((0, -R), "-iR", pos="below right")
    c.label((-D, 0), r"-\delta", pos="above right", size="footnotesize")
    c.label((0.75, 0.68), "C_+", pos="above right")
    c.label((-D, -0.5), "C_-", pos="right")
    c.label((-0.93, 0.4), "C_-'", pos="above left")
