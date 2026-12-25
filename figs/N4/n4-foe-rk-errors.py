"""N4, Chapter 1, fig:foe-rk-errors. The errors of Euler's, Heun's and the Runge-Kutta method against the step.

For y' = y, y(0) = 1 and the steps h = 0.1 * 2^(-j), j = 0, ..., 5, the program runs the three methods to t = 1
and plots log10 of |y_n - e| against log10 h. The values agree with the Go package examples/N4/rk (TestOrder,
run on server3), whose numbers are copied below, to 4 significant digits. When h is halved the errors shrink by
the factors 1.99, 3.99 and 15.96 between the last two steps: the orders 1, 2 and 4. For y' = y one step of RK4
multiplies y by 1 + h + h^2/2 + h^3/6 + h^4/24, and the program checks this too.
"""

import math

from mhb.figlib import WIDE, figure, style

GO_RK4 = [2.0843e-06, 1.3580e-07, 8.6662e-09, 5.4730e-10, 3.4385e-11]


def run(n, method):
    h, y = 1 / n, 1.0
    for _ in range(n):
        if method == "euler":
            y = y + h * y
        elif method == "heun":
            y = y + h / 2 * (y + (y + h * y))
        else:
            k1 = y
            k2 = y + h / 2 * k1
            k3 = y + h / 2 * k2
            k4 = y + h * k3
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return abs(y - math.e)


NS = [10 * 2 ** j for j in range(6)]
ERR = {m: [run(n, m) for n in NS] for m in ("euler", "heun", "rk4")}
for a, b in zip(ERR["rk4"], GO_RK4):
    assert abs(a - b) / b < 1e-3
for n in NS:
    h = 1 / n
    g = (1 + h + h * h / 2 + h ** 3 / 6 + h ** 4 / 24) ** n
    assert abs(abs(g - math.e) - run(n, "rk4")) < 1e-12
RATIO = [ERR[m][4] / ERR[m][5] for m in ("euler", "heun", "rk4")]
assert [round(r, 2) for r in RATIO] == [1.99, 3.99, 15.96], RATIO

LX = [math.log10(1 / n) for n in NS]
ALT = ("Three rows of six points on logarithmic axes, error against step. The points of Euler's method lie on a line "
       "of slope 1, from about 0.1 down to 0.004. The points of Heun's method lie on a line of slope 2, from 0.004 "
       "down to 0.000004. The points of the Runge-Kutta method lie on a line of slope 4, from 0.000002 down to about "
       "2 times 10 to the power -12.")
H_IN = 2.5


@figure("n4-foe-rk-errors", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def rk_errors(c):
    x0, x1, y0, y1 = -2.7, -0.8, -12, 0
    c.view(x0 - 0.1, x1 + 0.6, y0 - 0.6, y1 + 0.6)
    xt = [-2.5, -2, -1.5, -1]
    yt = [-12, -10, -8, -6, -4, -2, 0]
    c.axes(x0, x1, y0, y1, xlabel="h", ylabel=r"\text{error}", xticks=xt, yticks=yt,
           xticklabels=["", r"10^{-2}", "", r"10^{-1}"], yticklabels=[rf"10^{{{t}}}" for t in yt],
           origin=(x0, y0), zero="")
    marks = {"euler": ("series1", False), "heun": ("series2", True), "rk4": ("series3", False)}
    names = {"euler": r"\text{Euler}", "heun": r"\text{Heun}", "rk4": r"\text{RK4}"}
    for m, (col, hol) in marks.items():
        pts = [(lx, math.log10(e)) for lx, e in zip(LX, ERR[m])]
        c.polyline(pts, color=col, width=style.CTRL, dash="dashed")
        for p in pts:
            c.point(p, r=1.8, color=col, hollow=hol)
        c.label(pts[0], names[m], pos="right", color=col, size="footnotesize")
