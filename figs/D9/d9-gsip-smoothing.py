"""D9, Chapter 9, fig:gsip-smoothing. The step f = 1{z <= 0} on the line and U_rho f for rho = 0.5, 0.8 and 0.95,
with U_rho f(z) = Phi(-rho z/sqrt(1 - rho^2)).

The program computes U_rho f(z) = E[f(rho z + sqrt(1 - rho^2) G)] by quadrature over G and checks it against the
closed form on a grid. It checks that each curve passes through (0, 1/2), that the slope at 0 is
-rho/sqrt(1 - rho^2) times Phi'(0), and that the curves grow steeper as rho grows.
"""

import math

from mhb.figlib import figure, style

RHOS = [0.5, 0.8, 0.95]


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def U(rho, z):
    return Phi(-rho * z / math.sqrt(1 - rho * rho))


def U_quad(rho, z, m=4000):
    s = math.sqrt(1 - rho * rho)
    h = 16 / m
    tot = 0.0
    for i in range(m):
        g = -8 + (i + 0.5) * h
        if rho * z + s * g <= 0:
            tot += math.exp(-g * g / 2) / math.sqrt(2 * math.pi) * h
    return tot


for rho in RHOS:
    for z in [-2.0, -0.7, 0.3, 1.5]:
        assert abs(U(rho, z) - U_quad(rho, z)) < 5e-3
    assert abs(U(rho, 0) - 0.5) < 1e-15
    slope = (U(rho, 1e-6) - U(rho, -1e-6)) / 2e-6
    assert abs(slope + rho / math.sqrt(1 - rho * rho) / math.sqrt(2 * math.pi)) < 1e-6
slopes = [rho / math.sqrt(1 - rho * rho) for rho in RHOS]
assert slopes == sorted(slopes)

ZS = [-3 + 6 * k / 300 for k in range(301)]
COLORS = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "dotted"]
KEY = [0.85, 0.7, 0.55]
# the key stands at z in [1.1, 1.6], where every curve is below 0.3
assert all(U(rho, 1.1) < 0.3 for rho in RHOS)

ALT = ("A step that is 1 to the left of 0 and 0 to the right, and three smooth curves that fall from near 1 to near "
       "0 and pass through the point 0, one half. The curve for rho 0.5 falls slowly; the curves for 0.8 and 0.95 "
       "fall faster and lie closer to the step. A key at the upper right names the three curves.")


@figure("d9-gsip-smoothing", size=(4.0, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-3, 3, 0, 1.05, xlabel="z", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.5, 1], over=0.2,
           origin=(-3, 0), zero="")
    c.segment((-3, 1), (0, 1), color="ink", width=style.CURVE)
    c.segment((0, 0), (3, 0), color="ink", width=style.CURVE)
    c.point((0, 1), color="ink", r=1.7)
    c.point((0, 0), color="ink", hollow=True, r=1.7)
    for rho, col, d in zip(RHOS, COLORS, DASH):
        c.curve([(z, U(rho, z)) for z in ZS], color=col, width=style.CURVE, dash=d)
    for y, rho, col, d in zip(KEY, RHOS, COLORS, DASH):
        c.segment((1.1, y), (1.6, y), color=col, width=style.CURVE, dash=d)
        c.label((1.6, y), r"\rho = %s" % rho, pos="right", color=col, size="footnotesize")
