"""N24, Chapter 8, fig:rhpr-setup. A closed curve with the two functions and the jump condition.

The curve is gamma(s) = r(s) e^{is} with r(s) = 1 + 0.1 cos 2s - 0.07 sin 3s. The program checks with the winding number
that the inside is on the left of the arrow.
"""

import cmath
import math

from mhb.figlib import FULL, figure

S = 0.3


def r(s):
    return 1 + 0.1 * math.cos(2 * s) - 0.07 * math.sin(3 * s)


def gamma(s):
    return r(s) * cmath.exp(1j * s)


def speed(s):
    return (-0.2 * math.sin(2 * s) - 0.21 * math.cos(3 * s) + 1j * r(s)) * cmath.exp(1j * s)


def turns(z, n=2000):
    ps = [gamma(2 * math.pi * i / n) - z for i in range(n + 1)]
    return round(sum(cmath.phase(q / p) for p, q in zip(ps, ps[1:])) / (2 * math.pi))


def normal(rho):
    return gamma(S) + 1j * rho * speed(S) / abs(speed(S))


assert turns(normal(0.4)) == 1 and turns(normal(-0.4)) == 0
assert abs((gamma(S + 1e-6) - gamma(S - 1e-6)) / 2e-6 - speed(S)) < 1e-6

ALT = ("A closed curve Gamma with an arrow that shows the counterclockwise direction. The inside is light and has the name D. "
       "Two arrows show how z comes to a point t of the curve, one from the inside with the name Phi plus and one from the outside with the "
       "name Phi minus. Beside the curve stands the equation Phi plus = G Phi minus + g.")


def xy(z):
    return z.real, z.imag


@figure("n24-rhpr-setup", size=(FULL * 0.72, 2.4), alt=ALT)
def setup(c):
    c.view(-1.3, 3.1, -1.15, 1.2)
    pts = [xy(gamma(2 * math.pi * i / 240)) for i in range(240)]
    c.region(pts, color="series1", k=0.88)
    c.path(pts, color="ink", width=1.2, closed=True)
    for a in (2.4, 4.4):
        c.arrow(xy(gamma(a)), xy(gamma(a + 0.06)), color="ink", width=1.2)
    c.arrow(xy(normal(0.5)), xy(normal(0.05)), color="series1", width=1.1)
    c.arrow(xy(normal(-0.5)), xy(normal(-0.05)), color="series2", width=1.1)
    c.point(xy(gamma(S)), color="ink", r=2.0)
    c.label(xy(gamma(S)), "t", pos=100, gap=4)
    c.label(xy(normal(0.5)), r"\Phi^+(t)", pos="left", color="series1", gap=3)
    c.label(xy(normal(-0.5)), r"\Phi^-(t)", pos="right", color="series2", gap=3)
    c.label((-0.35, -0.45), "D", pos="center")
    c.label(xy(gamma(2.75)), r"\Gamma", pos="left", gap=5)
    c.label((2.15, -0.45), r"\Phi^+ = G \, \Phi^- + g", pos="center")
