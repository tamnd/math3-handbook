"""N1, Chapter 17, fig:ode-euler-error. The error of Euler's and Heun's methods against the step, log-log.

For y' = y, y(0) = 1 and the steps h = 0.1 * 2^(-j), j = 0, ..., 7, the program computes the errors at x = 1 of
Euler's method and of Heun's method and plots log10 of the error against log10 h. The method: the two methods
are run here in Python, and the values are checked against the output of the Go program
examples/N1/euler/euler_test.go (TestOrder, run on server3) to 4 significant digits. The fitted slopes between
the last two steps are 1.999 and 3.998 when h is halved (error ratios), that is the orders 1 and 2. The dashed
guide lines have the slopes 1 and 2 and pass a little below the points.
"""

import math

from mhb.figlib import WIDE, figure, style

GO_EULER = [1.2454e-01, 6.4984e-02, 3.3218e-02, 1.6797e-02, 8.4463e-03, 4.2352e-03, 2.1206e-03, 1.0611e-03]
GO_HEUN = [4.2010e-03, 1.0908e-03, 2.7788e-04, 7.0127e-05, 1.7614e-05, 4.4139e-06, 1.1048e-06, 2.7636e-07]


def run(n, heun):
    h, y = 1 / n, 1.0
    for _ in range(n):
        if heun:
            s1 = y
            s2 = y + h * s1
            y = y + h * (s1 + s2) / 2
        else:
            y = y + h * y
    return abs(math.e - y)


NS = [10 * 2 ** j for j in range(8)]
EU = [run(n, False) for n in NS]
HE = [run(n, True) for n in NS]
for a, b in zip(EU + HE, GO_EULER + GO_HEUN):
    assert abs(a - b) / b < 1e-4
assert round(EU[-2] / EU[-1], 3) == 1.999 and round(HE[-2] / HE[-1], 3) == 3.998
assert abs(NS[-1] * EU[-1] - 1.3582) < 1e-4 and abs(NS[-1] ** 2 * HE[-1] - 0.4528) < 1e-4

LX = [math.log10(1 / n) for n in NS]
ALT = ("Two rows of eight points on logarithmic axes, error against step. The filled points of Euler's method "
       "fall on a line of slope 1, from about 0.12 at h = 0.1 to about 0.001 at h = 0.00078. The hollow points of "
       "Heun's method fall on a steeper line of slope 2, from 0.004 to 0.0000003.")


@figure("n1-euler-error", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def euler_error(c):
    x0, x1, y0, y1 = -3.4, -0.8, -7, 0
    c.view(x0, x1 + 0.3, y0 - 0.2, y1 + 0.4)
    xt = [-3, -2, -1]
    yt = [-7, -6, -5, -4, -3, -2, -1]
    c.axes(x0, x1, y0, y1, xlabel="h", ylabel=r"\text{error}", xticks=xt, yticks=yt,
           xticklabels=[rf"10^{{{t}}}" for t in xt], yticklabels=[rf"10^{{{t}}}" for t in yt],
           origin=(x0, y0), zero="")
    ga, gb = math.log10(EU[0]) - LX[0] - 0.25, math.log10(HE[0]) - 2 * LX[0] - 0.4
    c.segment((x0, ga + x0), (x1, ga + x1), color="muted", width=style.CTRL, dash="dashed")
    c.segment((x0, gb + 2 * x0), (x1, gb + 2 * x1), color="muted", width=style.CTRL, dash="dashed")
    for lx, e, hh in zip(LX, EU, HE):
        c.point((lx, math.log10(e)), r=1.8, color="ink")
        c.point((lx, math.log10(hh)), r=1.8, color="accent", hollow=True)
    c.label((LX[0], math.log10(EU[0])), r"\text{Euler}", pos="above left", size="footnotesize")
    c.label((LX[0], math.log10(HE[0])), r"\text{Heun}", pos="above left", color="accent", size="footnotesize")
    c.label((-2.2, ga - 2.2), r"\text{slope } 1", pos="below right", color="muted", size="footnotesize")
    c.label((-1.5, gb - 3.0), r"\text{slope } 2", pos="below right", color="muted", size="footnotesize")
