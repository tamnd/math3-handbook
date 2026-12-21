"""C4, Chapter 9, fig:ipm-multipliers. The error nu_k + 1 of the method of multipliers on the problem
min x^2 + y^2 subject to x + y = 1 (nu* = -1), with nu_0 = 0, for rho = 1 and rho = 10.

The minimizer of L_rho(., nu) is x = y = (rho - nu)/(2 + 2 rho), so h = 2x - 1 = -(nu + 1)/(1 + rho) and
the update nu <- nu + rho h gives nu_+ + 1 = (nu + 1)/(1 + rho). The program runs the method with this
closed form and checks that the errors are (1 + rho)^-k: 2^-k for rho = 1 and 11^-k for rho = 10 (TestMultipliers).
On a logarithmic axis they lie on lines of slope -log10(1 + rho)."""

import math

from mhb.figlib import WIDE, figure

K = 8


def run(rho):
    lam, out = 0.0, [1.0]
    for _ in range(K):
        x = (rho - lam) / (2 + 2 * rho)
        lam = lam + rho * (2 * x - 1)
        out.append(lam + 1)
    return out


ERR = {rho: run(rho) for rho in (1, 10)}
for rho, e in ERR.items():
    assert all(abs(v - (1 + rho) ** -k) <= 1e-12 * (1 + rho) ** -k + 4e-15 for k, v in enumerate(e))

ALT = ("A plot of the error of the multiplier, on a logarithmic scale from 10^-8 to 1, against the step k from 0 to "
       "8. The points for rho = 1 lie on a straight line that falls slowly, by a factor 2 at each step, to 0.004 at "
       "k = 8. The points for rho = 10 lie on a steeper straight line that falls by a factor 11 at each step, to "
       "about 5 10^-9 at k = 8, below the lowest mark 10^-8.")


@figure("c4-ipm-multipliers", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def multipliers(c):
    c.view(-0.8, 9.0, -9.2, 0.9)
    c.axes(0, 8.4, -8.5, 0, xlabel="k", ylabel="", origin=(0, -8.5), zero="", over=0.35,
           xticks=[0, 1, 2, 3, 4, 5, 6, 7, 8], yticks=[-8, -6, -4, -2, 0],
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for y in (-8, -6, -4, -2, 0):
        c.segment((0, y), (8.4, y), color="light", width=0.3)
    for rho, col in ((1, "series1"), (10, "series2")):
        pts = [(k, math.log10(v)) for k, v in enumerate(ERR[rho]) if math.log10(v) >= -8.5]
        c.polyline(pts, color=col, width=0.8)
        for q in pts:
            c.point(q, color=col, r=1.5)
    c.label((8, math.log10(ERR[1][8])), r"\rho = 1", pos="above", color="series1", size="footnotesize")
    c.label((5, math.log10(ERR[10][5])), r"\rho = 10", pos="above right", color="series2", size="footnotesize")
