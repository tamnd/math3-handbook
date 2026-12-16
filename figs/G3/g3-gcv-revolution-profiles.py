"""G3, Chapter 6, fig:gcv-revolution-profiles.

Left: the profile (phi(s), psi(s)) in the xz-plane, with phi(s) = 1.2 + 0.5 sin s for -pi <= s <= pi and
psi(s) = integral of sqrt(1 - phi'^2), so that s is arc length, and the axis of rotation. Right: the surface of
revolution of this profile. By prop:gcv-revolution, K = -phi''/phi = 0.5 sin s / (1.2 + 0.5 sin s). Where the
profile bends toward the axis (phi'' < 0, the bulge, 0 < s < pi) K is positive; where it bends away (phi'' > 0, the
waist, -pi < s < 0) K is negative; the parallels s = 0 and s = +-pi are parabolic.

The method: psi is computed by the trapezoid rule with 4000 steps for the drawing and by Simpson's rule for the
check. The program checks that the profile has unit
speed, and that K = (eg - f^2)/(EG - F^2) of thm:gcv-formulas, computed by central differences from
the chart (phi cos u, phi sin u, psi), agrees with -phi''/phi at sample points.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

S = np.linspace(-math.pi, math.pi, 4001)
PHI = 1.2 + 0.5 * np.sin(S)
dPHI = 0.5 * np.cos(S)
SPEED = np.sqrt(1 - dPHI ** 2)
PSI = np.concatenate([[0.0], np.cumsum((SPEED[1:] + SPEED[:-1]) / 2 * np.diff(S))])
PSI -= PSI[2000]


def prof(s):
    return float(np.interp(s, S, PHI)), float(np.interp(s, S, PSI))


def surf(u, s):
    r, z = prof(s)
    return np.array([r * math.cos(u), r * math.sin(u), z])


def psi(b, n=2000):
    """psi(b) by Simpson's rule, accurate to about 1e-13."""
    t = np.linspace(0, b, n + 1)
    y = np.sqrt(1 - 0.25 * np.cos(t) ** 2)
    return (b / n / 3) * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def chart_k(s, h=1e-3):
    x = lambda a, b: np.array([(1.2 + 0.5 * math.sin(b)) * math.cos(a), (1.2 + 0.5 * math.sin(b)) * math.sin(a),
                               psi(b)])
    c = x(0.3, s)
    xu = (x(0.3 + h, s) - x(0.3 - h, s)) / (2 * h)
    xv = (x(0.3, s + h) - x(0.3, s - h)) / (2 * h)
    xuu = (x(0.3 + h, s) - 2 * c + x(0.3 - h, s)) / h ** 2
    xvv = (x(0.3, s + h) - 2 * c + x(0.3, s - h)) / h ** 2
    xuv = (x(0.3 + h, s + h) - x(0.3 + h, s - h) - x(0.3 - h, s + h) + x(0.3 - h, s - h)) / (4 * h * h)
    n = np.cross(xu, xv)
    n /= np.linalg.norm(n)
    E, F, G = xu @ xu, xu @ xv, xv @ xv
    e, f, g = n @ xuu, n @ xuv, n @ xvv
    return (e * g - f * f) / (E * G - F * F)


STEP = np.hypot(np.diff(PHI), np.diff(PSI)) / np.diff(S)
assert np.max(np.abs(STEP - 1)) < 1e-6
for s in [-2.5, -1.0, 0.5, 2.0]:
    assert abs(chart_k(s) - 0.5 * math.sin(s) / (1.2 + 0.5 * math.sin(s))) < 1e-5
    assert abs(psi(s) - prof(s)[1]) < 1e-6
ALT = ("Two panels. Left: a vertical axis and, to its right, a wavy profile curve that comes close to the axis at a "
       "waist in its lower half and swells away from it at a bulge in its upper half. Right: the vase-shaped surface "
       "made by turning the curve about the axis, its bulge in one colour and its waist in another.")
WAIST = [s for s in S[::20] if s <= 0]
BULGE = [s for s in S[::20] if s >= 0]


@figure("g3-gcv-revolution-profiles", size=(FULL * 0.8, 2.6), panels=2, share=False, view=(-60, 18), alt=ALT)
def profiles(a, b):
    a.camera = None
    a.path([(0, PSI[0] - 0.2), (0, PSI[-1] + 0.3)], color="ink", width=0.5, arrow="->")
    a.label((0, PSI[-1] + 0.3), "z", pos="left", size="footnotesize")
    a.path([prof(s) for s in WAIST], color="series2", width=1.2)
    a.path([prof(s) for s in BULGE], color="series1", width=1.2)
    for s in (-math.pi, 0, math.pi):
        a.point(prof(s), color="ink")
    a.label(prof(-math.pi / 2), "K < 0", pos="right", size="footnotesize")
    a.label(prof(math.pi / 2), "K > 0", pos="right", size="footnotesize")
    s = Scene(b)
    s.surface(grid(surf, 0, 2 * math.pi, -math.pi, 0, 48, 16), color="series2", edge="series2", width=0.03,
              k=(0.25, 0.8))
    s.surface(grid(surf, 0, 2 * math.pi, 0, math.pi, 48, 16), color="series1", edge="series1", width=0.03,
              k=(0.25, 0.8))
    s.draw()
