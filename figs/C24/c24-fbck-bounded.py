"""C24, Chapter 1, fig:fbck-bounded. The system x' = x + u with |u| <= 1 from three starts under u = -1.

With a = 1 the starts that can be kept bounded are |x0| <= 1. Under u = -1 the solution is x(t) = 1 + (x0 - 1)e^t.
From 0.6 it reaches 0 at T = ln 2.5 = 0.91629 and stays there under u = 0; from 1 it stays at 1; from 1.2 it grows
as 1 + 0.2e^t. The program checks T and checks the formula against Runge-Kutta steps.
"""

import math

import numpy as np

from mhb.figlib import figure

A, TMAX = 1.0, 2.3
T = math.log(2.5)
assert round(T, 5) == 0.91629


def sol(x0, t):
    if x0 < 1 / A and t >= math.log(1 / (1 - A * x0)) / A:
        return 0.0
    return 1 / A + (x0 - 1 / A) * math.exp(A * t)


def rk4(x0, t1, n=4000):
    h, x = t1 / n, x0
    f = lambda x: A * x - 1
    for _ in range(n):
        k1 = f(x)
        k2 = f(x + h / 2 * k1)
        k3 = f(x + h / 2 * k2)
        k4 = f(x + h * k3)
        x += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x


for x0 in (0.6, 1.0, 1.2):
    assert abs(rk4(x0, 0.9) - sol(x0, 0.9)) < 1e-10
assert abs(sol(0.6, T - 1e-9)) < 1e-8 and sol(1.2, TMAX) < 3.0

ALT = ("Axes with the time t from 0 to 2.3 across and x up from -1 to 3. A shaded band covers -1 to 1. A curve from "
       "0.6 falls to 0 at t = 0.92 and then runs along 0. A line from 1 stays at 1, on the top edge of the band. A "
       "curve from 1.2 rises to about 2.99 at t = 2.3.")


@figure("c24-fbck-bounded", size=(4.25, 2.4), aspect="auto", alt=ALT)
def bounded(a):
    a.view(-0.45, 2.75, -1.35, 3.35)
    a.region([(0, -1), (TMAX, -1), (TMAX, 1), (0, 1)], color="series2")
    a.axes(0, 2.5, -1.2, 3.2, xlabel="t", ylabel="x", xticks=[T, 2], xticklabels=[r"\ln 2.5", "2"],
           yticks=[-1, 0, 1, 2, 3], origin=(0, -1.2))
    a.segment((0, 0), (TMAX, 0), color="muted", width=0.5)
    ts = np.linspace(0, TMAX, 300)
    for x0, color in ((0.6, "series1"), (1.0, "ink"), (1.2, "series3")):
        a.curve([(t, sol(x0, t)) for t in ts], color=color)
    a.point((T, 0), r=1.5, color="series1")
