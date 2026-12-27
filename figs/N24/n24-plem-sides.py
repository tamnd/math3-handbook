"""N24, Chapter 6, fig:plem-sides. A closed curve with its direction and points on a normal.

The curve is gamma(s) = r(s) e^{is} with r(s) = 1 + 0.12 cos 2s + 0.09 sin 3s, and z_rho(s) = gamma(s) + i rho gamma'(s).
The program checks that z_rho(s) is inside for rho > 0 and outside for rho < 0, with the index of the curve.
"""

import cmath
import math

from mhb.figlib import FULL, figure

S = 0.35
RHOS = (0.36, 0.2, 0.09)


def r(s):
    return 1 + 0.12 * math.cos(2 * s) + 0.09 * math.sin(3 * s)


def gamma(s):
    return r(s) * cmath.exp(1j * s)


def speed(s):
    return (-0.24 * math.sin(2 * s) + 0.27 * math.cos(3 * s) + 1j * r(s)) * cmath.exp(1j * s)


def index(z, n=2000):
    ps = [gamma(2 * math.pi * i / n) - z for i in range(n + 1)]
    return round(sum(cmath.phase(q / p) for p, q in zip(ps, ps[1:])) / (2 * math.pi))


def normal(rho):
    return gamma(S) + 1j * rho * speed(S)


assert all(index(normal(h)) == 1 and index(normal(-h)) == 0 for h in RHOS)
assert abs((gamma(S + 1e-6) - gamma(S - 1e-6)) / 2e-6 - speed(S)) < 1e-6

ALT = ("A closed curve with two arrows that show the counterclockwise direction. The inside is light and has the name D. "
       "A straight line crosses the curve at a right angle at a point t. Three dots on it come near t from the inside, "
       "and three other dots come near t from the outside.")


def xy(z):
    return z.real, z.imag


@figure("n24-plem-sides", size=(FULL * 0.72, 2.6), alt=ALT)
def sides(c):
    c.view(-1.35, 2.25, -1.15, 1.2)
    pts = [xy(gamma(2 * math.pi * i / 240)) for i in range(240)]
    c.region(pts, color="series1", k=0.88)
    c.path(pts, color="ink", width=1.2, closed=True)
    for a in (2.3, 4.4):
        c.arrow(xy(gamma(a)), xy(gamma(a + 0.06)), color="ink", width=1.2)
    c.segment(xy(normal(0.42)), xy(normal(-0.42)), color="muted", width=0.6)
    c.points([xy(normal(h)) for h in RHOS], color="series1", r=2.0)
    c.points([xy(normal(-h)) for h in RHOS], color="series2", r=2.0)
    c.point(xy(gamma(S)), color="ink", r=2.0)
    c.label(xy(gamma(S)), "t", pos=-45, gap=5)
    c.label(xy(normal(0.42)), r"z_\rho(s), \ \rho > 0", pos="left", size="footnotesize", color="series1", gap=3)
    c.label(xy(normal(-0.42)), r"z_\rho(s), \ \rho < 0", pos="right", size="footnotesize", color="series2", gap=3)
    c.label((-0.4, -0.25), "D", pos="center")
    c.label(xy(gamma(2.75)), r"\Gamma", pos="left", gap=5)
