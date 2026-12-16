"""C1, Chapter 10, fig:osm-order-check. The error at t = 2 of six one-step methods for y' = y cos t, y(0) = 1, whose
solution is exp(sin t), with n = 10, 20, ..., 320 steps. The methods are Euler's method and the implicit Euler method
(order 1), Heun's method and the trapezoidal method (order 2), Heun's method of order 3 and the classical Runge-Kutta
method. The program checks that the measured order log2(e(h) / e(h/2)) from the last two steps is within 0.05 of 1,
1, 2, 2, 3 and 4."""

import math

from _c1 import logaxes
from _osm import HEUN3, euler, explicit, fcos, heun, implicit_euler, jcos, rk4, solve, trapezoid
from mhb.figlib import WIDE, figure

NS = [10, 20, 40, 80, 160, 320]
EXACT = math.exp(math.sin(2))
METHODS = [("euler", euler, 1, "series1", "solid"), ("implicit", implicit_euler(jcos), 1, "series1", "dashed"),
           ("heun", heun, 2, "series2", "solid"), ("trapezoid", trapezoid(jcos), 2, "series2", "dashed"),
           ("heun3", explicit(*HEUN3), 3, "series3", "solid"), ("rk4", rk4, 4, "series4", "solid")]
ERR, ORD = {}, {}
for name, step, p, _, _ in METHODS:
    ERR[name] = [abs(solve(step, fcos, 0, [1.0], 2 / n, n)[-1][0] - EXACT) for n in NS]
    ORD[name] = math.log2(ERR[name][-2] / ERR[name][-1])
    assert abs(ORD[name] - p) < 0.05, (name, ORD[name])

ALT = ("A plot of the error at t = 2 against the step h from 0.006 to 0.2, both on scales of powers of ten. Four "
       "groups of falling lines. Euler's method and the implicit Euler method lie on top of each other with slope 1, "
       "from 0.15 to 5 x 10^-3. Heun's method and the trapezoidal method lie close together with slope 2, from 0.02 "
       "to 10^-5. Heun's method of order 3 falls with slope 3 to 3 x 10^-9, and the classical Runge-Kutta method "
       "with slope 4 to 2 x 10^-11. Each line is marked with its measured order: 1.00, 1.00, 2.00, 2.00, 2.96 and "
       "4.00.")


@figure("c1-osm-order-check", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, -2.5, 0, -12, 0, xlabel="h", ylabel="\\text{error}", xticks=[-2, -1, 0], yticks=[-12, -8, -4, 0],
            over=0.1)
    for name, _, _, col, dash in METHODS:
        pts = [(math.log10(2 / n), math.log10(e)) for n, e in zip(NS, ERR[name])]
        c.polyline(pts, color=col, width=1.0, dash=dash)
        for p in pts:
            c.point(p, r=1.0, color=col)
    o = {k: f"{v:.2f}" for k, v in ORD.items()}
    labels = (("euler", 0, f"\\text{{Euler, implicit Euler: }} {o['euler']}, {o['implicit']}", "series1", "right"),
              ("heun", 0, f"\\text{{Heun, trapezoidal: }} {o['heun']}, {o['trapezoid']}", "series2", "right"),
              ("heun3", 2, f"\\text{{Heun 3: }} {o['heun3']}", "series3", "above left"),
              ("rk4", 2, f"\\text{{RK4: }} {o['rk4']}", "series4", "below right"))
    for a, i, lab, col, pos in labels:
        c.label((math.log10(2 / NS[i]), math.log10(ERR[a][i])), lab, pos=pos, size="footnotesize", color=col, gap=4)
