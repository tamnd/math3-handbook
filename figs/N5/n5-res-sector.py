"""N5, Chapter 6, fig:res-sector.

The sector contour with R = 2: the segment [0, R], the arc from R to R e^{i pi/4} and the ray back to 0. On the arc
|e^{-z^2}| = e^{-R^2 cos 2 theta}, which is e^{-4} = 0.018 at theta = 0 and rises to 1 at theta = pi/4. On the ray
e^{-z^2} has the modulus 1.

The method: the program checks the moduli on the arc and on the ray, and checks that the integral of e^{-z^2} around
the closed sector is close to 0.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R = 2.0
assert abs(math.exp(-R * R) - 0.018) < 5e-4
arc = [abs(cmath.exp(-(R * cmath.exp(1j * math.pi / 4 * k / 100)) ** 2)) for k in range(101)]
assert abs(arc[0] - math.exp(-4)) < 1e-12 and abs(arc[-1] - 1) < 1e-12
assert all(arc[k] < arc[k + 1] for k in range(100))
assert all(abs(abs(cmath.exp(-(t * cmath.exp(1j * math.pi / 4)) ** 2)) - 1) < 1e-12 for t in (0.3, 1.0, 1.7))
m = 4000
P = [complex(R * k / m, 0) for k in range(m)]
P += [R * cmath.exp(1j * math.pi / 4 * k / m) for k in range(m)]
P += [R * (1 - k / m) * cmath.exp(1j * math.pi / 4) for k in range(m)]
n = len(P)
loop = sum(cmath.exp(-((P[k] + P[(k + 1) % n]) / 2) ** 2) * (P[(k + 1) % n] - P[k]) for k in range(n))
assert abs(loop) < 1e-5

ALT = ("A shaded sector of radius 2 between the positive real axis and the ray at 45 degrees. Arrows run right "
       "along the axis, counterclockwise along the arc and back to 0 along the ray.")


@figure("n5-res-sector", size=(FULL * 0.5, 1.6), aspect="equal", alt=ALT)
def sector(c):
    c.view(-0.4, 2.85, -0.35, 2.1)
    c.axes(0, 2.4, 0, 1.6, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[2],
           xticklabels=["R"], yticks=[], zero="0")
    pts = [(0, 0)] + [(R * math.cos(math.pi / 4 * k / 60), R * math.sin(math.pi / 4 * k / 60)) for k in range(61)]
    c.region(pts, color="accent", k=0.85)
    c.curve(pts + [(0, 0)], color="accent")
    c.arrow((0.8, 0), (1.2, 0), color="accent")
    c.arrow((R * math.cos(0.35), R * math.sin(0.35)), (R * math.cos(0.45), R * math.sin(0.45)), color="accent")
    c.arrow((1.0, 1.0), (0.7, 0.7), color="accent")
    c.label((R * math.cos(math.pi / 4), R * math.sin(math.pi / 4)), r"R e^{i\pi/4}", pos="above",
            size="footnotesize")
