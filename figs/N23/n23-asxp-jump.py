"""N23, Chapter 5, fig:asxp-jump. The two limits of S at a point -y of the cut, and the two paths in the plane of t.

S(x) is the integral of e^(-t)/(1 + xt) over a ray arg t = phi with |phi + arg x| < 180 and |phi| < 90 degrees. For x near -y
from above the ray phi = -phi_0 is allowed, and from below the ray phi_0. The program takes y = 1/2 and phi_0 = 35
degrees, computes both integrals with the rule of Simpson, and checks S_+ - S_- = -(2 pi i/y) e^(-1/y) and that the value
S_+ is the limit of S(-y + i eps).
"""

import cmath
import math

from mhb.figlib import FULL, figure

Y, PHI = 0.5, 35


def ray(x, deg, top=60.0, m=12000):
    u = cmath.exp(1j * math.radians(deg))
    h = top / m
    v = [u * cmath.exp(-u * k * h) / (1 + x * u * k * h) for k in range(m + 1)]
    return h / 3 * (v[0] + v[-1] + 4 * sum(v[1:-1:2]) + 2 * sum(v[2:-1:2]))


PLUS, MINUS = ray(-Y, -PHI), ray(-Y, PHI)
assert abs(PLUS - MINUS + 2j * math.pi / Y * math.exp(-1 / Y)) < 1e-9
assert abs(ray(-Y + 0.05j, 0) - ray(-Y + 0.05j, -PHI)) < 1e-6 and abs(ray(-Y + 1e-7j, -PHI) - PLUS) < 1e-5


def at(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


ALT = ("Left: a plane with a thick line from the left to 0. Two curved arrows start at a point on the positive axis and end at the "
       "same point of the thick line, one from above and one from below. Right: a plane with a dot on the "
       "positive axis. From 0 one straight arrow goes up to the right above the dot, and one goes down to the right "
       "below it.")


@figure("n23-asxp-jump", size=(FULL, 2.0), alt=ALT, panels=2)
def jump(left, right):
    left.view(-3.6, 3.0, -2.2, 2.2)
    left.arrow((0, 0), (2.8, 0), color="muted", width=0.6)
    left.arrow((0, -2.1), (0, 2.1), color="muted", width=0.6)
    left.segment((-3.5, 0), (0, 0), color="ink", width=1.8)
    left.label((2.6, 1.9), "x", pos="center", size="small")
    r, start = 1.6, 1.6
    for s, col, name in ((1, "series1", "S_+"), (-1, "series2", "S_-")):
        left.path([at(r, s * t) for t in range(6, 175, 3)] + [at(r, s * 175)], color=col, width=1.2, arrow="->")
        left.label(at(r, s * 125), name, pos=s * 125, size="footnotesize", color=col, gap=3)
    left.point((start, 0), color="ink", r=1.6)
    left.point((-r, 0), color="ink", r=2.0)
    left.label((-r, 0), "-y", pos="below left", size="footnotesize", gap=5)
    left.label((0, 0), "0", pos="below right", size="footnotesize", gap=3)
    right.view(-1.4, 5.2, -2.2, 2.2)
    right.arrow((-1.2, 0), (5.0, 0), color="muted", width=0.6)
    right.arrow((0, -2.1), (0, 2.1), color="muted", width=0.6)
    right.label((4.9, 1.9), "t", pos="center", size="small")
    for s, col, name in ((-1, "series1", "S_+"), (1, "series2", "S_-")):
        right.arrow((0, 0), at(3.4, s * PHI), color=col, width=1.2)
        right.label(at(2.3, s * PHI), name, pos="above left" if s > 0 else "below left", size="footnotesize", color=col,
                    gap=3)
    right.point((2, 0), color="ink", r=2.0)
    right.label((2, 0), r"\tfrac1y", pos="below right", size="footnotesize", gap=3)
    right.label((0, 0), "0", pos="below left", size="footnotesize", gap=3)
