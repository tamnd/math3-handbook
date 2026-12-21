"""N4, Chapter 3, fig:exu-opening. Solutions of y' = y^2 that blow up in finite time.

The solutions with y(0) = c are y = c / (1 - c t), on (-inf, 1/c) for c > 0. The program draws them for c = 1, 2, 4
up to the height 9, with the vertical asymptotes t = 1/c dashed, and checks the formula against the classical
Runge-Kutta method and that each solution passes the height 9 before its asymptote.
"""

from n4kit import rk4

from mhb.figlib import WIDE, figure, style

CS = (1.0, 2.0, 4.0)
T0, T1, Y1 = -2.0, 1.4, 9.0


def sol(c, t):
    return c / (1 - c * t)


for c0 in CS:
    ts, xs = rk4(lambda t, x: [x[0] ** 2], [c0], 0.0, 0.5 / c0, 400)
    assert abs(xs[-1, 0] - sol(c0, ts[-1])) < 1e-9
    assert sol(c0, (1 - c0 / Y1) / c0) > Y1 - 1e-9

ALT = ("Three increasing curves against t that start near 0 at the left and rise steeply to the top of the picture. "
       "Each one approaches a dashed vertical line, at t = 1/4, 1/2 and 1, without crossing it.")
H_IN = 2.6


@figure("n4-exu-opening", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def opening(c):
    c.view(T0 - 0.15, T1 + 0.3, -0.9, Y1 + 0.9)
    c.axes(T0, T1, 0, Y1, xlabel="t", ylabel="y", xticks=[-2, -1, 0.25, 0.5, 1],
           xticklabels=["-2", "-1", r"\tfrac14", r"\tfrac12", "1"], yticks=[2, 4, 6, 8], halo=True)
    for k, c0 in enumerate(CS):
        tend = (1 - c0 / Y1) / c0
        n = 300
        ts = [tend - (tend - T0) * (1 - i / n) ** 3 for i in range(n + 1)]
        pts = [(t, sol(c0, t)) for t in ts]
        c.curve(pts, color=f"series{k + 1}", width=style.CURVE)
        c.segment((1 / c0, 0), (1 / c0, Y1 + 0.3), color="muted", width=style.CTRL, dash="dashed")
        yl = {1.0: 4.0, 2.0: 6.0, 4.0: 8.0}[c0]
        c.label(((1 - c0 / yl) / c0, yl), f"c = {int(c0)}", pos="right", color=f"series{k + 1}", size="footnotesize",
                halo=True)
