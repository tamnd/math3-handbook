"""N4, Chapter 1, fig:foe-hysteresis. The S-shaped curve of equilibria of y' = r + y - y^3, and the jumps.

The equilibria satisfy r = y^3 - y. The branch |y| > 1/sqrt(3) attracts (f_y = 1 - 3y^2 < 0) and is solid; the
middle branch repels and is dashed. The folds are at y = -+1/sqrt(3), r = +-2/(3 sqrt 3) = +-0.3849. When r grows
slowly past 0.3849 the state on the lower branch jumps up to the upper branch at y = 2/sqrt(3); when r falls past
-0.3849 it jumps down to y = -2/sqrt(3). The program checks the folds, the landing points as double roots, and
the sign of f_y on the branches.
"""

import math

from mhb.figlib import WIDE, figure, style

S = 1 / math.sqrt(3)
RF = 2 / (3 * math.sqrt(3))
assert abs(RF - 0.3849) < 1e-4
assert abs((S ** 3 - S) + RF) < 1e-15 and abs(((-S) ** 3 + S) - RF) < 1e-15
for sgn in (1, -1):
    land = sgn * 2 * S
    assert abs(land ** 3 - land - sgn * RF) < 1e-12
assert all(1 - 3 * y * y < 0 for y in (0.6, 1.0, -0.6, -1.3)) and 1 - 3 * 0.5 ** 2 > 0


def branch(y0, y1, n=120):
    return [(y ** 3 - y, y) for y in [y0 + (y1 - y0) * k / n for k in range(n + 1)]]


ALT = ("An S-shaped curve in the (r, y) plane, the set r = y cubed minus y. The upper and lower arms are solid, "
       "the middle part between the two folds is dashed. Arrows show a cycle: along the lower arm to the right "
       "up to its fold at r = 0.385, a vertical jump up to the upper arm, along the upper arm to the left to its "
       "fold at r = -0.385, and a vertical jump down to the lower arm.")
H_IN = 2.4


@figure("n4-foe-hysteresis", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def hysteresis(c):
    c.view(-1.2, 1.35, -1.6, 1.65)
    c.axes(-1.0, 1.0, -1.45, 1.45, xlabel="r", ylabel="y", xticks=[-1, -0.5, 0.5, 1], yticks=[-1, 1], halo=True)
    c.curve(branch(-1.4, -S), color="accent")
    c.curve(branch(S, 1.4), color="accent")
    c.curve(branch(-S, S), color="accent", dash="dashed")
    c.arrow((RF, -S + 0.05), (RF, 2 * S - 0.06), color="ink", width=style.VECTOR)
    c.arrow((-RF, S - 0.05), (-RF, -2 * S + 0.06), color="ink", width=style.VECTOR)
    c.path(branch(-1.13, -1.0, 20), color="ink", width=style.VECTOR, arrow="->")
    c.path(branch(1.13, 1.0, 20), color="ink", width=style.VECTOR, arrow="->")
