"""C23, Chapter 1, fig:popu-cusp. The fold curve of the budworm model x' = rx(1 - x/q) - x^2/(1 + x^2) in the
(q, r) plane.

The curve is q = 2x^3/(x^2 - 1), r = 2x^3/(1 + x^2)^2 for x > 1. Its two branches meet at the cusp
(3 sqrt 3, 3 sqrt 3 / 8). Between them the model has three positive equilibria. The program checks the cusp and the
two points r = 0.5595 and r = 0.3840 of the line q = 10.
"""

import math

from mhb.figlib import FULL, figure


def fold(x):
    return 2 * x ** 3 / (x * x - 1), 2 * x ** 3 / (1 + x * x) ** 2


def root(g, a, b):
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if (g(m) < 0) == (g(a) < 0) else (a, m)
    return (a + b) / 2


S3 = math.sqrt(3)
QC, RC = fold(S3)
assert abs(QC - 3 * S3) < 1e-12 and abs(RC - 3 * S3 / 8) < 1e-12
cubic = lambda x: 2 * x ** 3 - 10 * x * x + 10
X1, X2 = root(cubic, 1, S3), root(cubic, S3, 5)
RP, RM = fold(X1)[1], fold(X2)[1]
assert abs(RP - 0.5595) < 5e-5 and abs(RM - 0.3840) < 5e-5
edge = lambda x: 2 * x ** 3 - 30 * x * x + 30                  # both branches end at q = 30
E1, E2 = root(edge, 1, S3), root(edge, S3, 20)
UPPER = [fold(S3 + (E1 - S3) * k / 400) for k in range(401)]   # x from sqrt 3 down towards 1
LOWER = [fold(S3 + (E2 - S3) * (k / 400) ** 2) for k in range(401)]
assert abs(UPPER[-1][0] - 30) < 1e-9 and abs(LOWER[-1][0] - 30) < 1e-9

ALT = ("Two curves in the plane with q across from 0 to 30 and r up from 0 to 0.7. They start together at a sharp "
       "point, the cusp, at q = 5.20 and r = 0.65. The upper curve falls towards r = 0.5 and the lower curve falls "
       "towards 0 as q grows. The wedge between them is marked as the region with three equilibria. A vertical "
       "line at q = 10 cuts the curves at r = 0.384 and r = 0.560.")


@figure("c23-popu-cusp", size=(0.8 * FULL, 2.4), aspect="auto", alt=ALT)
def cusp(c):
    c.axes(0, 30, 0, 0.75, xlabel="q", ylabel="r", xticks=[5, 10, 15, 20, 25, 30], yticks=[0.25, 0.5, 0.75],
           over=0.04)
    c.region([(QC, RC)] + UPPER[1:] + LOWER[::-1], color="series1")
    c.curve(UPPER, color="series1")
    c.curve(LOWER, color="series1")
    c.helper((10, 0), (10, 0.72))
    c.point((QC, RC), "\\text{cusp}", pos="above left", size="footnotesize")
    c.point((10, RP), "0.560", pos="above right", size="footnotesize")
    c.point((10, RM), "0.384", pos="below left", size="footnotesize")
    c.text((21, 0.33), "three equilibria", size="footnotesize")
    c.text((21, 0.63), "one equilibrium, high", size="footnotesize", color="muted")
    c.text((21, 0.07), "one equilibrium, low", size="footnotesize", color="muted")
