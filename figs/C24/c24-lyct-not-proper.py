"""C24, Chapter 5, fig:lyct-not-proper. A Lyapunov function that is not radially unbounded, Section 5.2.

The system is x' = -6x / (1 + x^2)^2 + 2y, y' = -2(x + y) / (1 + x^2)^2 with V = x^2 / (1 + x^2) + y^2.
The figure shows the level sets V = 0.2, 0.5, 0.8 (closed curves) and V = 1.2 (two curves without end), the
dashed curve psi = (x - sqrt 2) y = 2, the dotted line x = sqrt 2, and the solution from (2, 4) up to x = 9.
The program integrates the solution with RK4 and checks that V decreases, that x > sqrt 2 and psi > 2 along it,
and that |y| < 4.1.
"""

import math

import numpy as np

from mhb.figlib import figure

H, R2, XR = 0.001, math.sqrt(2), 9.0


def fld(p):
    x, y = p
    q = (1 + x * x) ** 2
    return np.array([-6 * x / q + 2 * y, -2 * (x + y) / q])


def vfun(p):
    return p[0] ** 2 / (1 + p[0] ** 2) + p[1] ** 2


def rk4(p):
    k1 = fld(p)
    k2 = fld(p + H / 2 * k1)
    k3 = fld(p + H / 2 * k2)
    k4 = fld(p + H * k3)
    return p + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


p = np.array([2.0, 4.0])
PATH = [tuple(p)]
last = vfun(p)
i = 0
while p[0] < XR:
    p = rk4(p)
    i += 1
    v = vfun(p)
    assert v < last and p[0] > R2 and (p[0] - R2) * p[1] > 2 and abs(p[1]) < 4.1
    last = v
    if i % 20 == 0:
        PATH.append(tuple(p))
PATH.append(tuple(p))


def closed(c):
    pts = []
    for j in range(361):
        f = 2 * math.pi * j / 360
        s = c * math.sin(f) ** 2
        x = math.copysign(math.sqrt(s / (1 - s)), math.sin(f))
        pts.append((x, math.sqrt(c) * math.cos(f)))
    return pts


XS = np.linspace(-3.0, XR, 241)
OPEN_UP = [(x, math.sqrt(1.2 - x * x / (1 + x * x))) for x in XS]
OPEN_LO = [(x, -math.sqrt(1.2 - x * x / (1 + x * x))) for x in XS]
PSI = [(x, 2 / (x - R2)) for x in np.linspace(R2 + 2 / 4.6, XR, 200)]

ALT = ("Axes with x from -3 to 9 and y from -1.5 to 4.6. Three nested closed curves around the origin are the levels "
       "V = 0.2, 0.5 and 0.8; the widest reaches x = 2 and -2. Two curves, at heights about 1.1 and -1.1 "
       "over x = 0 and about 0.46 and -0.46 near x = 9, run across the whole picture: the level V = 1.2. A dotted vertical line is x = sqrt 2. A dashed hyperbola falls from the top near "
       "x = 1.9 toward y = 0.3 at x = 9. A solid curve starts at the dot (2, 4) and runs to the right near y = 3.94, "
       "above the hyperbola.")


@figure("c24-lyct-not-proper", size=(3.9, 2.5), aspect="auto", alt=ALT)
def notproper(a):
    a.view(-3.4, 9.8, -1.9, 4.95)
    a.axes(-3.1, 9.4, -1.6, 4.7, xlabel="x", ylabel="y", xticks=[2, 4, 6, 8], yticks=[1, 2, 3, 4], over=0.25,
           bare=("y1", "0"))
    for c in (0.2, 0.5, 0.8):
        a.curve(closed(c), color="ink", width=0.6)
    a.curve(OPEN_UP, color="ink", width=0.6)
    a.curve(OPEN_LO, color="ink", width=0.6)
    a.segment((R2, -1.6), (R2, 4.7), color="muted", width=0.6, dash="dotted")
    a.curve(PSI, color="muted", width=0.8, dash="dashed")
    a.curve(PATH, color="accent")
    a.point((2.0, 4.0), color="ink")
    a.label((3.0, 2 / (3.0 - R2)), r"\psi = 2", pos="above right", gap=3)
    a.label((-2.2, math.sqrt(1.2 - 4.84 / 5.84)), "V = 1.2", pos="above", gap=3)
