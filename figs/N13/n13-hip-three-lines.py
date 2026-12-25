"""N13, Chapter 2, fig:hip-three-lines. log M_x for F(z) = exp(3 z^2 - 2 z) in the strip 0 <= Re z <= 1.

|F(x + iy)| = exp(3 x^2 - 2 x - 3 y^2), so log M_x = 3 x^2 - 2 x, with the values 0 and 1 at the ends. The chord is
log(M_0^(1-x) M_1^x) = x. The program checks this against samples of |F| and the two values at x = 1/3.
"""

import cmath
import math

from mhb.figlib import figure


def log_m(x):
    return 3 * x * x - 2 * x


for k in range(11):
    x = k / 10
    big = max(abs(cmath.exp(3 * complex(x, j / 50) ** 2 - 2 * complex(x, j / 50))) for j in range(-100, 101))
    assert abs(big - math.exp(log_m(x))) < 1e-12 and log_m(x) <= x + 1e-12
assert round(math.exp(log_m(1 / 3)), 4) == 0.7165 and round(math.exp(1 / 3), 4) == 1.3956

ALT = ("Two graphs over 0 <= x <= 1. The dashed chord goes from (0, 0) to (1, 1). The solid curve 3x^2 - 2x has the "
       "same ends, falls to -1/3 at x = 1/3 and stays below the chord. The two values at x = 1/3 are marked.")


@figure("n13-hip-three-lines", size=(3.6, 2.6), aspect="auto", alt=ALT)
def three_lines(c):
    c.axes(0, 1, -0.4, 1, xlabel="x", ylabel="", xticks=[1], xticklabels=["1"],
           yticks=[-1 / 3, 1], yticklabels=[r"-\frac13", "1"], over=0.1)
    c.segment((0, 0), (1, 1), color="muted", width=1.0, dash="dashed")
    c.function(log_m, 0, 1, color="accent", width=1.4)
    c.segment((1 / 3, log_m(1 / 3)), (1 / 3, 1 / 3), color="light", width=0.6)
    c.segment((1 / 3, -0.012), (1 / 3, 0.012), color="ink", width=0.7)
    c.label((1 / 3, 0), r"\frac13", pos="below right", size="scriptsize")
    c.point((1 / 3, 1 / 3), r=1.4, color="muted")
    c.point((1 / 3, log_m(1 / 3)), r=1.4, color="accent")
    c.label((0.55, 0.55), r"\log(M_0^{1-x} M_1^x)", pos="above left", color="muted", size="scriptsize")
    c.label((0.75, log_m(0.75)), r"\log M_x", pos="below right", color="accent", size="scriptsize")
