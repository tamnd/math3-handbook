"""P7, Chapter 6, fig:dlth-boundary. The distribution functions of max(Z, 0)^2 and of Z^2 for a standard normal Z, with the values
2.706 and 3.841 at the height 0.95.
"""

import math
from statistics import NormalDist

from mhb.figlib import WIDE, figure


def chi1(x):
    return math.erf(math.sqrt(x / 2))


def half(x):
    return 0.5 + chi1(x) / 2


C_HALF = NormalDist().inv_cdf(0.95) ** 2
C_FULL = NormalDist().inv_cdf(0.975) ** 2
assert abs(C_HALF - 2.706) < 5e-4 and abs(C_FULL - 3.841) < 5e-4
assert abs(half(C_HALF) - 0.95) < 1e-9 and abs(chi1(C_FULL) - 0.95) < 1e-9

XS = [0.0015 * i * i for i in range(61)]
ALT = ("Two rising curves over the positive axis. The solid one jumps at 0 to the height 0.5 and reaches 0.95 at 2.706. The dashed one "
       "starts at 0 and reaches 0.95 at 3.841. A thin horizontal line marks the height 0.95.")


@figure("p7-dlth-boundary", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def boundary(c):
    c.axes(-0.7, 5.6, 0, 1.05, xlabel="x", ylabel="", xticks=[C_HALF, C_FULL], xticklabels=["2.706", "3.841"], yticks=[0.5, 0.95],
           over=0.1, zero="")
    c.construction((0, 0.95), (C_FULL, 0.95))
    c.helper((C_HALF, 0), (C_HALF, 0.95))
    c.helper((C_FULL, 0), (C_FULL, 0.95))
    c.curve([(x, chi1(x)) for x in XS], color="ink", width=0.9, dash="dashed")
    c.curve([(-0.7, 0), (0, 0)])
    c.curve([(x, half(x)) for x in XS])
    c.point((0, 0.5), color="accent", r=1.6)
    c.point((C_HALF, 0.95), r=1.4)
    c.point((C_FULL, 0.95), r=1.4)
