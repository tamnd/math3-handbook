"""C24, Chapter 1, fig:fbck-broom. The angle of a broom and of a pencil on a hand at rest, on a logarithmic scale.

For small angles theta'' = lambda^2 theta with lambda = sqrt(g / l) and g = 9.81, so theta(t) = 0.001 cosh(lambda t)
from theta(0) = 0.001 and theta'(0) = 0. The angle reaches 1 rad at arccosh(1000) / lambda: 2.43 s for l = 1 and
0.94 s for l = 0.15. The program checks these times, the rate 1 / lambda = 0.319 s, and it integrates the full
pendulum theta'' = lambda^2 sin(theta) with Runge-Kutta steps to print its time to 1 rad for the text.
"""

import math

import numpy as np

from mhb.figlib import figure

G = 9.81
LAM = {1.0: math.sqrt(G / 1.0), 0.15: math.sqrt(G / 0.15)}
TIME = {l: math.acosh(1000) / lam for l, lam in LAM.items()}
assert round(LAM[1.0], 3) == 3.132 and round(1 / LAM[1.0], 3) == 0.319 and round(LAM[0.15], 3) == 8.087
assert round(TIME[1.0], 2) == 2.43 and round(TIME[0.15], 2) == 0.94 and round(math.acosh(1000), 3) == 7.601
assert round(math.acosh(1000) / math.sqrt(G / 2.0), 2) == 3.43


def full_time(lam, h=1e-5):
    """The time at which theta'' = lam^2 sin(theta) from (0.001, 0) reaches 1 rad."""
    th, om, t = 0.001, 0.0, 0.0
    f = lambda a, b: (b, lam * lam * math.sin(a))
    while th < 1:
        k1 = f(th, om)
        k2 = f(th + h / 2 * k1[0], om + h / 2 * k1[1])
        k3 = f(th + h / 2 * k2[0], om + h / 2 * k2[1])
        k4 = f(th + h * k3[0], om + h * k3[1])
        th += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        om += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        t += h
    return t


if __name__ == "__main__":
    print("full pendulum, l = 1:", round(full_time(LAM[1.0]), 3), " l = 0.15:", round(full_time(LAM[0.15]), 3))


def curve(l):
    lam = LAM[l]
    return [(t, math.log10(0.001 * math.cosh(lam * t))) for t in np.linspace(0, TIME[l], 200)]


ALT = ("Axes with the time t from 0 to 2.6 seconds across and the angle up on a logarithmic scale from 0.001 to 1 "
       "radian. Two curves start flat at 0.001 and then rise along nearly straight lines. The steep one, the "
       "pencil, reaches 1 radian at 0.94 seconds; the other one, the broom, reaches it at 2.43 seconds.")


@figure("c24-fbck-broom", size=(4.25, 2.2), aspect="auto", alt=ALT)
def broom(a):
    a.view(-0.35, 3.0, -3.45, 0.55)
    a.axes(0, 2.6, -3, 0.2, xlabel="t", ylabel=r"\theta", xticks=[0.94, 2.43], xticklabels=["0.94", "2.43"],
           yticks=[-3, -2, -1, 0], yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(0, -3), over=0.15)
    a.segment((0, 0), (2.6, 0), color="muted", width=0.5)
    a.curve(curve(0.15), color="accent")
    a.curve(curve(1.0), color="ink", width=0.8)
    a.text((0.55, -1.0), "pencil", pos="left", color="accent")
    a.text((1.85, -1.15), "broom", pos="right")
