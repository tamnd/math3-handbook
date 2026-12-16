"""N4, Chapter 4, fig:dep-order. The global errors of Euler's, Heun's and the Runge-Kutta method against the work.

The pendulum x' = v, v' = -sin x with (x, v)(0) = (1, 0), solved to t = 10 with n = 100 * 2^j steps,
j = 0, ..., 6. The work is the number of evaluations of the field: n, 2n and 4n. The error is the largest
difference of the two coordinates from a run of the Runge-Kutta method with 40000 steps, which agrees with the
run with 20000 steps to 10^-14. The figure draws log10 of the error against log10 of the work. The program checks
the slopes between the last two points of each method: -1, -2 and -4 to within 0.02, and that the Runge-Kutta
method with 1600 evaluations is more accurate than Euler's method with 6400 by a factor of more than 10^5.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style


def f(t, y):
    return np.array([y[1], -math.sin(y[0])])


def run(m, n, T=10.0):
    h, y, t = T / n, np.array([1.0, 0.0]), 0.0
    for _ in range(n):
        if m == "euler":
            y = y + h * f(t, y)
        elif m == "heun":
            k1 = f(t, y)
            k2 = f(t + h, y + h * k1)
            y = y + h / 2 * (k1 + k2)
        else:
            k1 = f(t, y)
            k2 = f(t + h / 2, y + h / 2 * k1)
            k3 = f(t + h / 2, y + h / 2 * k2)
            k4 = f(t + h, y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
    return y


REF = run("rk4", 40000)
assert np.max(np.abs(run("rk4", 20000) - REF)) < 1e-13
NS = [100 * 2 ** j for j in range(7)]
STAGES = {"euler": 1, "heun": 2, "rk4": 4}
ERR = {m: [float(np.max(np.abs(run(m, n) - REF))) for n in NS] for m in STAGES}
for m, p in (("euler", 1), ("heun", 2), ("rk4", 4)):
    assert abs(math.log2(ERR[m][-2] / ERR[m][-1]) - p) < 0.02, (m, ERR[m])
assert ERR["euler"][-1] / ERR["rk4"][4] > 1e5

ALT = ("Three rows of seven points on logarithmic axes, error against the number of evaluations of the field. "
       "Euler's points fall slowly, on a line of slope minus 1, from 0.5 to 0.007. Heun's points fall on a line "
       "of slope minus 2, from 0.01 to 0.000002. The Runge-Kutta points fall on a line of slope minus 4, from "
       "0.000004 to about 10 to the power minus 13.")
H_IN = 2.5


@figure("n4-dep-order", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def order(c):
    x0, x1, y0, y1 = 1.8, 4.6, -14, 0
    c.view(x0 - 0.35, x1 + 0.7, y0 - 0.9, y1 + 0.9)
    xt = [2, 3, 4]
    yt = [-14, -12, -10, -8, -6, -4, -2, 0]
    c.axes(x0, x1, y0, y1, xlabel=r"\text{work}", ylabel=r"\text{error}", xticks=xt, yticks=yt,
           xticklabels=[rf"10^{{{t}}}" for t in xt], yticklabels=[rf"10^{{{t}}}" for t in yt], origin=(x0, y0),
           zero="")
    marks = {"euler": ("series1", False), "heun": ("series2", True), "rk4": ("series3", False)}
    names = {"euler": r"\text{Euler}", "heun": r"\text{Heun}", "rk4": r"\text{RK4}"}
    for m, (col, hol) in marks.items():
        pts = [(math.log10(STAGES[m] * n), math.log10(e)) for n, e in zip(NS, ERR[m])]
        c.polyline(pts, color=col, width=style.CTRL, dash="dashed")
        for p in pts:
            c.point(p, r=1.8, color=col, hollow=hol)
        c.label(pts[-1], names[m], pos="right", color=col, size="footnotesize")
