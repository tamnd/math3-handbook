"""G4, Chapter 10, fig:drc-mayer-vietoris.

Three panels for the circle S^1 = U u V, with U the circle without the bottom point (angle -pi/2) and V the circle
without the top point (angle pi/2). U n V has the components A (angles in (-pi/2, pi/2), on the right) and B (angles
in (pi/2, 3 pi/2), on the left). (a) The arcs U and V drawn just outside and inside the circle. (b) The function
rho_U = S((d - 0.4)/(pi - 0.8)) against the angle in [-pi/2, 3 pi/2], where d is the distance of the angle from
-pi/2 and S is the smooth step g(x)/(g(x) + g(1 - x)) with g(x) = exp(-1/x) for x > 0 and 0 otherwise. (c) The
coefficient of d rho_U on A, extended by 0, the form of eq:drc-connecting for sigma = 1 on A and 0 on B.

The program checks that rho_U = 0 within 0.4 of the bottom point and rho_U = 1 within 0.4 of the top point, so that
supp rho_U lies in U and supp(1 - rho_U) lies in V, and that the integral of d rho_U over A is 1 and over B is -1,
by the trapezoid rule with 4000 steps.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

PI = math.pi


def g(x):
    return math.exp(-1 / x) if x > 0 else 0.0


def S(x):
    return g(x) / (g(x) + g(1 - x))


def rho(t):
    d = abs(t + PI / 2)
    d = min(d, 2 * PI - d)
    return S((d - 0.4) / (PI - 0.8))


def drho(t, h=1e-6):
    return (rho(t + h) - rho(t - h)) / (2 * h)


assert all(rho(t) == 0 for t in np.linspace(-PI / 2 - 0.39, -PI / 2 + 0.39, 41))
assert all(rho(t) == 1 for t in np.linspace(PI / 2 - 0.39, PI / 2 + 0.39, 41))
TA = np.linspace(-PI / 2 + 1e-9, PI / 2 - 1e-9, 4001)
TB = np.linspace(PI / 2 + 1e-9, 3 * PI / 2 - 1e-9, 4001)
IA = float(np.trapezoid([drho(t) for t in TA], TA))
IB = float(np.trapezoid([drho(t) for t in TB], TB))
assert abs(IA - 1) < 1e-4 and abs(IB + 1) < 1e-4
ALT = ("Three panels. On the left, a circle with an outer arc U that misses the bottom point and an inner arc V "
       "that misses the top point; the right half is labelled A and the left half B. In the middle, a graph that "
       "is 0 at the ends, rises smoothly to 1 across A, stays at 1 near the top point and falls back across B. "
       "On the right, a single smooth bump over A with area 1, and zero over B.")


@figure("g4-drc-mayer-vietoris", size=(FULL, 2.1), panels=3, ratios=(1, 1.3, 1.3), share=False, alt=ALT)
def mv(a, b, c):
    a.view(-1.7, 1.7, -1.7, 1.7)
    a.circle((0, 0), 1, color="muted", width=0.5)
    a.arc((0, 0), 1.18, -84, 264, color="series1", width=1.1)
    a.arc((0, 0), 0.82, 96, 444, color="series2", width=1.1)
    a.point((0, -1), hollow=True)
    a.point((0, 1), hollow=True)
    a.label((-0.85, -1.05), "U", pos="below left", color="series1")
    a.label((0, 0), "V", pos="center", color="series2")
    a.label((1.0, 0), "A", pos="right", gap=6)
    a.label((-1.0, 0), "B", pos="left", gap=6)
    ts = np.linspace(-PI / 2, 3 * PI / 2, 401)
    ticks = dict(xticks=(-PI / 2, PI / 2, 3 * PI / 2), xticklabels=(r"-\pi/2", r"\pi/2", r"3\pi/2"))
    b.axes(-PI / 2, 3 * PI / 2, 0, 1.2, xlabel=r"\theta", ylabel=r"\rho_U", yticks=(1,), origin=(-PI / 2, 0), **ticks)
    b.path([(t, rho(t)) for t in ts], color="series1", width=1.1)
    b.label((0, 0.5), "A", pos="right", gap=4)
    b.label((PI, 0.5), "B", pos="left", gap=4)
    c.axes(-PI / 2, 3 * PI / 2, 0, 1.0, xlabel=r"\theta", ylabel="", yticks=(), origin=(-PI / 2, 0), **ticks)
    bump = [(t, drho(t)) for t in TA[::20]]
    c.path(bump + [(PI / 2, 0), (-PI / 2, 0)], color=None, fill=tint("series2", 0.8), closed=True)
    c.path(bump, color="series2", width=1.1)
    c.path([(PI / 2, 0), (3 * PI / 2, 0)], color="series2", width=1.1)
    c.label((0, max(drho(t) for t in TA[::20])), r"\int_A = 1", pos="above", size="footnotesize", gap=2)
