"""C24, Chapter 1, fig:fbck-integral. The error of a tank under the proportional law and under the integral law.

The tank is x' = u + d with d = -1 (a leak of 1) and x(0) = 0. The law u = -2x gives x = -(1 - e^{-2t}) / 2, which
tends to -0.5. The law u = -2x - 2 int_0^t x gives x'' + 2x' + 2x = 0 with x(0) = 0 and x'(0) = -1, so
x = -e^{-t} sin t, which tends to 0. The program checks both formulas against Runge-Kutta steps of the closed loops,
and it checks that the control of the integral law tends to 1.
"""

import math

import numpy as np

from mhb.figlib import figure

D, K, KI, T = -1.0, 2.0, 2.0, 6.0


def p_law(t):
    return -(1 - math.exp(-2 * t)) / 2


def pi_law(t):
    return -math.exp(-t) * math.sin(t)


def rk4(f, y, t1, n=6000):
    h = t1 / n
    y = np.array(y, float)
    for _ in range(n):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y


for t1 in (0.5, 1.0, 3.0, T):
    xp = rk4(lambda y: np.array([-K * y[0] + D]), [0.0], t1)[0]
    x, z = rk4(lambda y: np.array([-K * y[0] - KI * y[1] + D, y[0]]), [0.0, 0.0], t1)
    assert abs(xp - p_law(t1)) < 1e-9 and abs(x - pi_law(t1)) < 1e-9
x, z = rk4(lambda y: np.array([-K * y[0] - KI * y[1] + D, y[0]]), [0.0, 0.0], 30.0, n=30000)
assert abs(-K * x - KI * z - 1.0) < 1e-9   # the control tends to -d/b = 1
assert abs(min(pi_law(t) for t in np.linspace(0, T, 6001)) - pi_law(math.pi / 4)) < 1e-6

ALT = ("Axes with the time t from 0 to 6 across and the error x up, from -0.5 to 0. Both curves start at 0. The "
       "proportional curve falls and levels off at -0.5, on a dashed line. The integral curve falls to about -0.32 "
       "near t = 0.8 and then comes back to 0.")


@figure("c24-fbck-integral", size=(4.25, 2.0), aspect="auto", alt=ALT)
def integral(a):
    a.view(-0.7, 6.6, -0.72, 0.17)
    a.axes(0, 6.2, -0.58, 0.06, xlabel="t", ylabel="x", xticks=[2, 4, 6], yticks=[-0.5, 0], yticklabels=["-0.5", "0"],
           origin=(0, -0.58), over=0.05)
    a.segment((0, -0.5), (6.0, -0.5), color="muted", width=0.5, dash="dashed")
    a.segment((0, 0), (6.0, 0), color="muted", width=0.5)
    ts = np.linspace(0, T, 300)
    a.curve([(t, p_law(t)) for t in ts], color="ink", width=0.8)
    a.curve([(t, pi_law(t)) for t in ts], color="accent")
    a.text((4.2, -0.47), "proportional", pos="above")
    a.text((1.9, -0.27), "integral", pos="right", color="accent")
