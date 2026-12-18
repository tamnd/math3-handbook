"""N10, Chapter 7, fig:logi-opening. The bifurcation diagram of the logistic family f(x) = mu x (1 - x) for
2.8 <= mu <= 4.

For each of 260 columns of mu the program follows the orbit of 1/2, drops 1000 steps of transient and marks the
cells of a grid of 130 rows that the next 5000 points fall in, darker where more points fall, as alg:logi-diagram of the Go package
examples/N10/logistic does. The ticks mark the first flips mu_1 = 3 and mu_2 = 1 + sqrt 6, the limit
mu_inf = 3.5699456 of the cascade and the opening 1 + sqrt 8 of the window of period three. The program checks the
periods that it sees at mu = 2.9, 3.2, 3.5, 3.55 and 3.835 (1, 2, 4, 8 and 3), and that at mu = 3.9 no period up to
64 appears.
"""

import math

from logikit import MU_INF, diagram, draw_diagram, period

from mhb.figlib import FULL, figure

for mu, p in [(2.9, 1), (3.2, 2), (3.5, 4), (3.55, 8), (3.835, 3), (3.9, 0)]:
    assert period(mu) == p, (mu, period(mu))

M0, M1, NX, NY = 2.8, 4.0, 260, 130
COLS = diagram(M0, M1, 0.0, 1.0, NX, NY, keep=5000)
SX = 3.0      # the canvas stretches mu by SX so that the window is wider than tall

ALT = ("The bifurcation diagram of the logistic family: the parameter mu from 2.8 to 4 across, the points of the "
       "attractor up. One branch splits in two at mu = 3, each branch splits again at 1 plus the square root of 6, "
       "the splittings crowd towards 3.57, after which the points fill bands, broken by white windows; the widest "
       "window, of period three, opens at 1 plus the square root of 8.")


@figure("n10-logi-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.view(SX * M0 - 0.1, SX * M1 + 0.25, -0.12, 1.12)
    draw_diagram(c, COLS, M0, M1, 0.0, 1.0, NY, sx=SX)
    ticks = [(3, "3"), (1 + math.sqrt(6), r"1+\sqrt{6}"), (MU_INF, r"\mu_\infty"), (1 + math.sqrt(8), r"1+\sqrt{8}"),
             (4, "4")]
    c.axes(SX * M0, SX * M1, 0, 1, xlabel=r"\mu", ylabel="x", xticks=[SX * t for t, _ in ticks],
           xticklabels=[lab for _, lab in ticks], yticks=[0.5, 1], origin=(SX * M0, 0), zero="", over=0.08)
