"""N4, Chapter 12, fig:pbt-glycolysis. Sel'kov's model x' = -x + a y + x^2 y, y' = b - a y - x^2 y with a = 0.08 and
b = 0.6.

The pentagon has the corners (0, 0), (0, b/a), (b, b/a), (xc, yc) and (xc, 0), where (xc, yc) is the point where the
line x + y = b + b/a meets the nullcline y = x/(a + x^2), found by bisection on [1, 8.1]. The program checks the sign
conditions of ex:pbt-glycolysis at 50 points of each side, the trace and determinant at the equilibrium, and finds
the cycle as the fixed point of the return map to the horizontal half-line to the right of the equilibrium. It checks
the period 9.6226 to three places and the range of x on the cycle, 0.245 to 1.518, to three places.
"""

import numpy as np
from n4kit import draw_orbit
from pbtkit import cycle, solve

from mhb.figlib import WIDE, figure, style

A, B = 0.08, 0.6


def sel(p):
    x, y = p
    return np.array([-x + A * y + x * x * y, B - A * y - x * x * y])


lo, hi = 1.0, 8.1
for _ in range(80):
    mid = (lo + hi) / 2
    if mid / (A + mid * mid) - (B + B / A - mid) < 0:
        lo = mid
    else:
        hi = mid
XC = lo
YC = XC / (A + XC * XC)
assert 7.9 < XC < 8.0
CORNERS = [(0.0, 0.0), (0.0, B / A), (B, B / A), (XC, YC), (XC, 0.0)]
for t in np.linspace(0, 1, 50):
    assert sel((0.0, t * B / A))[0] >= 0
    assert sel((t * XC, 0.0))[1] > 0
    assert sel((t * B, B / A))[1] <= 0
    x = B + t * (XC - B)
    assert sum(sel((x, B + B / A - x))) <= 1e-12
    assert sel((XC, t * YC))[0] <= 1e-12
PEQ = np.array([B, B / (A + B * B)])
J = np.array([[-1 + 2 * PEQ[0] * PEQ[1], A + B * B], [-2 * PEQ[0] * PEQ[1], -(A + B * B)]])
assert np.trace(J) > 0 and abs(np.linalg.det(J) - (A + B * B)) < 1e-12
S, T, CYC = cycle(sel, PEQ, (1, 0), 0.3, 0.6, 0.005)
assert abs(T - 9.6226) < 1e-3, T
assert abs(CYC[:, 0].min() - 0.245) < 1e-3 and abs(CYC[:, 0].max() - 1.518) < 1e-3
IN = solve(sel, PEQ + (0.05, 0.0), 60.0, 12000)
OUT = solve(sel, (5.0, 2.5), 40.0, 8000)
BOX = (-0.3, 8.4, -0.3, 8.0)
XS = np.linspace(0.0, 8.3, 400)

ALT = ("A grey pentagon fills most of a square window: its left side is on the vertical axis, its bottom on the "
       "horizontal axis, its top is horizontal, a slanted side goes down to the right, and a short vertical side "
       "closes it. One dashed curve rises from the origin to a hump and falls again, and another falls from the top "
       "left corner; both flatten out along the horizontal axis. A small accent loop sits near the lower left "
       "corner; one grey orbit spirals out to it from the equilibrium and another comes in from the middle of the "
       "pentagon.")


@figure("n4-pbt-glycolysis", size=(WIDE, 2.8), alt=ALT)
def glycolysis(c):
    c.region(CORNERS, color="muted", k=0.88)
    c.view(*BOX)
    c.axes(0, 8.3, 0, 7.9, xlabel="x", ylabel="y", xticks=[2, 4, 6, 8], yticks=[2, 4, 6], zero="0")
    c.path(CORNERS, color="ink", width=style.VECTOR, closed=True)
    for g in (lambda x: x / (A + x * x), lambda x: B / (A + x * x)):
        c.path([(float(x), float(g(x))) for x in XS if g(x) < 7.9], color="muted", width=style.CTRL, dash="dashed")
    draw_orbit(c, IN[::6], BOX, at=0.2, color="muted")
    draw_orbit(c, OUT[::2], BOX, at=0.15, color="muted")
    c.path([tuple(map(float, p)) for p in CYC[::10]], color="accent", width=style.CURVE, closed=True)
    c.point(tuple(PEQ), color="ink", r=1.6)
    c.label((2.6, 3.6), "K", size="footnotesize", halo=True)
