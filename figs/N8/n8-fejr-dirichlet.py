"""N8, Chapter 2, fig:fejr-dirichlet. The Dirichlet kernels D_5 and D_10 on [-pi, pi], with the envelope.

D_N(t) = sin((N + 1/2) t) / sin(t/2), with D_N(0) = 2N + 1: the peaks are 11 and 21. The program checks the closed
form against 1 + 2 sum cos(kt), the mean 1 by a midpoint rule, that both kernels take negative values, and that
|D_N| <= 1/|sin(t/2)| (the dashed envelope).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def D(n, t):
    s = math.sin(t / 2)
    return 2 * n + 1 if abs(s) < 1e-12 else math.sin((n + 0.5) * t) / s


M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]
for n in (5, 10):
    assert D(n, 0) == 2 * n + 1
    for t in (0.3, 1.7, -2.9):
        assert abs(D(n, t) - (1 + 2 * sum(math.cos(k * t) for k in range(1, n + 1)))) < 1e-12
    assert abs(sum(D(n, t) for t in MID) / M - 1) < 1e-9
    assert min(D(n, t) for t in MID) < -1
    assert all(abs(D(n, t)) <= 1 / abs(math.sin(t / 2)) + 1e-12 for t in MID)

ALT = ("On the interval from -pi to pi, two Dirichlet kernels. D_10 has a tall peak of height 21 at 0 and D_5 a peak "
       "of height 11; away from 0 both oscillate above and below the axis. Two thin dashed curves, plus and minus "
       "1/|sin(t/2)|, enclose the oscillations of both kernels; they fall from large values near 0 to the size 1 at "
       "the ends.")


@figure("n8-fejr-dirichlet", size=(FULL * 0.95, 2.4), aspect="auto", alt=ALT)
def dirichlet(c):
    c.axes(-PI - 0.1, PI + 0.3, -6.5, 22, xlabel="t", ylabel="", xticks=[-PI, PI], xticklabels=[r"-\pi", r"\pi"],
           yticks=[11, 21], over=0.8, zero="")
    for sgn in (1, -1):
        for a, b in ((-PI, -0.09), (0.09, PI)):
            c.function(lambda t, s=sgn: s / math.sin(t / 2), a, b, n=300, ymax=22, color="muted", width=0.5,
                       dash="dashed")
    c.function(lambda t: D(5, t), -PI, PI, n=800, color="series1", width=0.8)
    c.function(lambda t: D(10, t), -PI, PI, n=1200, color="series2", width=1.0, dash="dashed")
    c.label((0.32, 11), "D_5", pos="right", size="footnotesize", color="series1", gap=2)
    c.label((0.16, 19.5), "D_{10}", pos="right", size="footnotesize", color="series2", gap=3)
    c.label((-2.4, 1 / math.sin(1.2)), r"\frac{1}{\sin(t/2)}", pos="above", size="scriptsize", color="muted", gap=3)
