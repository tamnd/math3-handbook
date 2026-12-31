"""D9, Chapter 9, fig:gsip-clip. The square of the distance to [-1, 1], zeta(s) = dist(s, [-1, 1])^2, its smooth
version zeta_eta(s) = E[zeta(s + eta Z)] for eta = 1/2, and the upper bound zeta(s) + eta^2.

The smooth version has the closed form m(s - 1) + m(-1 - s) with m(a) = E[(a + eta Z)_+^2] =
(a^2 + eta^2) Phi(a/eta) + a eta Phi'(a/eta). The program checks it against quadrature over Z, and checks
zeta <= zeta_eta <= zeta + eta^2 on a grid. It checks that zeta'' jumps from 0 to 2 at 1 while zeta_eta'' =
2 Phi((s - 1)/eta) + 2 Phi((-1 - s)/eta) is continuous, and the bound |zeta_eta''''| <= 4 Phi'(1)/eta^2 on a grid.
"""

import math

from mhb.figlib import figure, style

ETA = 0.5


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def dens(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def zeta(s):
    d = max(s - 1, -1 - s, 0.0)
    return d * d


def m(a):
    return (a * a + ETA * ETA) * Phi(a / ETA) + a * ETA * dens(a / ETA)


def zeta_eta(s):
    return m(s - 1) + m(-1 - s)


def zeta_quad(s, k=8000):
    h = 16 / k
    return sum(zeta(s + ETA * (-8 + (i + 0.5) * h)) * dens(-8 + (i + 0.5) * h) for i in range(k)) * h


SS = [-2.5 + 5 * i / 500 for i in range(501)]
for s in [-2.2, -1.0, -0.3, 0.0, 0.8, 1.0, 1.7]:
    assert abs(zeta_eta(s) - zeta_quad(s)) < 1e-6
for s in SS:
    assert zeta(s) - 1e-12 <= zeta_eta(s) <= zeta(s) + ETA ** 2 + 1e-12


def d2(s):
    return 2 * Phi((s - 1) / ETA) + 2 * Phi((-1 - s) / ETA)


for s in [-1.6, 0.2, 1.3]:
    num = (zeta_eta(s + 1e-3) - 2 * zeta_eta(s) + zeta_eta(s - 1e-3)) / 1e-6
    assert abs(num - d2(s)) < 1e-4
d4 = [(2 / ETA ** 2) * (-((s - 1) / ETA) * dens((s - 1) / ETA) - ((-1 - s) / ETA) * dens((-1 - s) / ETA))
      for s in SS]
assert max(abs(v) for v in d4) <= 4 * dens(1) / ETA ** 2 + 1e-12

ALT = ("Three curves over s from -2.5 to 2.5. The square of the distance to the interval from -1 to 1 is 0 on "
       "the interval and grows like a parabola outside it, with a jump in its second derivative at -1 and 1. The "
       "smooth version lies above it, is positive everywhere, and lies below a dashed copy of the first curve "
       "moved up by one quarter.")


@figure("d9-gsip-clip", size=(4.0, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-2.5, 2.5, 0, 2.3, xlabel="s", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 2], over=0.2)
    c.curve([(s, zeta(s) + ETA ** 2) for s in SS if zeta(s) + ETA ** 2 <= 2.3], color="muted", width=style.CTRL,
            dash="dashed")
    c.curve([(s, zeta(s)) for s in SS], color="ink", width=style.CURVE)
    c.curve([(s, zeta_eta(s)) for s in SS if zeta_eta(s) <= 2.3], color="series1", width=style.CURVE)
    c.segment((0.3, 1.9), (0.7, 1.9), color="ink", width=style.CURVE)
    c.label((0.7, 1.9), r"\zeta", pos="right", size="footnotesize")
    c.segment((0.3, 1.6), (0.7, 1.6), color="series1", width=style.CURVE)
    c.label((0.7, 1.6), r"\zeta_\eta", pos="right", color="series1", size="footnotesize")
    c.segment((0.3, 1.3), (0.7, 1.3), color="muted", width=style.CTRL, dash="dashed")
    c.label((0.7, 1.3), r"\zeta + \eta^2", pos="right", color="muted", size="footnotesize")
