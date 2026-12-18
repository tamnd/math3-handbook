"""N10, Chapter 10, fig:chao-lyapunov-logistic. The Lyapunov exponent of the logistic map f(x) = mu x (1 - x)
under its bifurcation diagram, for 2.8 <= mu <= 4.

Above: the bifurcation diagram, as in alg:logi-diagram of Chapter 7, from the orbit of 1/2 on a grid of 220 columns
and 70 rows. Below: lambda(mu), the mean of log |mu (1 - 2 x_k)| over 4000 steps of the orbit of 0.3 after 2000
steps of transient, at 600 parameters, cut off at -2 where an attracting cycle is close to superstable. The exponent
is negative where the attractor is a cycle, touches 0 at each flip of the cascade, is positive on most of the
chaotic range, dips below 0 in each white window of the diagram, and is log 2 at mu = 4. The program checks
lambda(4) = log 2 to 0.02, lambda < 0 at mu = 3.2, 3.5 and 3.835 (cycles of periods 2, 4 and 3), lambda > 0.4 at
mu = 3.9, and lambda < 0.01 at every grid parameter below 3.56.
"""

import math

from chaokit import logistic_exponent
from logikit import MU_INF, diagram, draw_diagram

from mhb.figlib import FULL, figure, style

M0, M1, NX = 2.8, 4.0, 600
MUS = [M0 + (M1 - M0) * (k + 0.5) / NX for k in range(NX)]
LAM = [logistic_exponent(m) for m in MUS]
assert abs(logistic_exponent(4.0) - math.log(2)) < 0.02
assert all(logistic_exponent(m) < 0 for m in (3.2, 3.5, 3.835))
assert logistic_exponent(3.9) > 0.4
assert max(lam for m, lam in zip(MUS, LAM) if m < 3.56) < 0.01
COLS = diagram(M0, M1, 0.0, 1.0, 220, 70, keep=2000)
SX = 3.0       # the canvas stretches mu by SX
SL = 0.5       # and lambda by SL
TOP = 0.85     # the bottom of the diagram, above the axis of lambda
SD = 1.6      # the height of the diagram

ALT = ("Two pictures over one axis of mu from 2.8 to 4. Above, the bifurcation diagram: one branch, splitting into "
       "two, four and more, then bands with white windows. Below, the curve of the Lyapunov exponent: below zero, "
       "rising to touch zero at each splitting with downward spikes between, then mostly above zero after 3.57, "
       "with downward spikes at the windows, and ending at log 2.")


@figure("n10-chao-lyapunov-logistic", size=(FULL, 3.2), aspect="auto", alt=ALT)
def lyapunov(c):
    c.view(SX * M0 - 0.45, SX * M1 + 0.3, -2 * SL - 0.35, TOP + SD + 0.05)
    draw_diagram(c, COLS, M0, M1, 0.0, 1.0, 70, sx=SX, sy=SD, oy=TOP)
    c.path([(SX * M0, TOP), (SX * M1, TOP)], color="muted", width=style.AXIS)
    c.label((SX * M0, TOP + SD / 2), "x", pos="left", gap=6)
    c.path([(SX * M0, 0), (SX * M1, 0)], color="light", width=style.GRID)
    c.curve([(SX * m, SL * max(lam, -2)) for m, lam in zip(MUS, LAM)], color="ink", width=style.VECTOR)
    ticks = [(3, "3"), (MU_INF, r"\mu_\infty"), (4, "4")]
    c.axes(SX * M0, SX * M1, -2 * SL, 0.8 * SL, xlabel=r"\mu", ylabel=r"\lambda", xticks=[SX * t for t, _ in ticks],
           xticklabels=[s for _, s in ticks], yticks=[-SL, 0, SL * math.log(2)],
           yticklabels=["-1", "0", r"\log 2"], origin=(SX * M0, -2 * SL), zero="", over=0.08)
    for t, _ in ticks:
        c.helper((SX * t, -2 * SL), (SX * t, TOP + SD))
