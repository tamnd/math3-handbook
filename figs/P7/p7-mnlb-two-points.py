"""P7, Chapter 8, fig:mnlb-two-points. The normal density f_0 around x_0 and f_1 = f_0 + a K((x - x_0)/h) with the bump K of the
proof, h = 0.5 and a = 0.1. The program checks that the added part has the integral 0 and computes the distance of the two laws.
"""

import math

from mhb.figlib import WIDE, figure

HEIGHT, H = 0.1, 0.5


def eta(u):
    return math.exp(1 - 1 / (1 - u * u)) if abs(u) < 1 else 0.0


def zero(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def one(x):
    return zero(x) + HEIGHT * (eta(x / H) - eta(x / H - 2))


STEP = 0.001
CELLS = [-3 + STEP * (i + 0.5) for i in range(6000)]
assert abs(sum(one(x) - zero(x) for x in CELLS) * STEP) < 1e-9
DISTANCE = sum(abs(one(x) - zero(x)) for x in CELLS) * STEP / 2
assert abs(DISTANCE - 0.060) < 5e-4
assert min(one(x) for x in CELLS) > 0 and abs(one(0) - zero(0) - HEIGHT) < 1e-12

XS = [-3 + 0.04 * i for i in range(151)]
ALT = ("A solid bell curve with its top at x_0. A dashed curve covers it except near x_0. There it has a bump that is higher at x_0, "
       "and a hollow of the same size to the right of it. A double arrow at x_0 from one curve to the other has the length 2s.")


@figure("p7-mnlb-two-points", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def two_points(c):
    c.axes(-3, 3, 0, 0.52, xlabel="x", ylabel="", xticks=[0], xticklabels=["x_0"], yticks=[], over=0.05, zero="", origin=(-3, 0))
    c.curve([(x, zero(x)) for x in XS])
    c.curve([(x, one(x)) for x in XS if -0.53 < x < 1.53], color="ink", width=0.9, dash="dashed")
    c.arrow((0, zero(0)), (0, one(0)), width=0.6, both=True)
    c.label((0, zero(0) + HEIGHT / 2), "2s", pos="right", size="footnotesize")
    c.label((-1.0, zero(-1.0)), "f_0", pos="above left", size="footnotesize")
    c.label((0.98, one(0.98)), "f_1", pos="below left", size="footnotesize")
