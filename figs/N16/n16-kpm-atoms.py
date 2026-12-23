"""N16, Chapter 7, fig:kpm-atoms. The coefficients of 0.3 delta_0.2 + 0.2 delta_(sqrt 2 - 1) + 0.5 rho.

Here rho has the coefficients 0.9^|n|. The grey points are |hat sigma(n)|^2 and the line shows their means over
0 <= n < N. The program asserts that the mean over 10^5 terms is 0.13 up to 10^-3, and that the means in the picture
stay within 0.03 of 0.13 from N = 60 on and within 0.01 from N = 200 on.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def coefficient(n):
    return (0.3 * cmath.exp(2j * math.pi * n * 0.2) + 0.2 * cmath.exp(2j * math.pi * n * (math.sqrt(2) - 1))
            + 0.5 * 0.9 ** n)


N = 240
SQ, MEAN, total = [], [], 0.0
for n in range(100000):
    v = abs(coefficient(n)) ** 2
    total += v
    if n <= N:
        SQ.append(v)
        MEAN.append(total / (n + 1))
assert abs(total / 100000 - 0.13) < 1e-3
assert all(abs(m - 0.13) < 0.03 for m in MEAN[59:])
assert all(abs(m - 0.13) < 0.01 for m in MEAN[199:])
assert abs(SQ[0] - 1) < 1e-12

ALT = ("Grey points over n from 0 to 240 begin at height 1 and later oscillate between 0.01 and 0.25. A line for the "
       "means falls from 1 and comes close to a dashed horizontal line at the height 0.13.")


@figure("n16-kpm-atoms", size=(FULL * 0.9, 2.1), aspect="auto", alt=ALT)
def atoms(c):
    c.axes(0, 246, 0, 1.05, xlabel="N", ylabel="", xticks=[60, 120, 180, 240], xticklabels=["60", "120", "180", "240"],
           yticks=[0.13, 0.5, 1], yticklabels=["0.13", "0.5", "1"], origin=(0, 0), zero="0", over=0.0)
    c.segment((0, 0.13), (244, 0.13), color="ink", width=0.7, dash="dashed")
    for n, v in enumerate(SQ):
        c.point((n, v), color="muted", r=0.9)
    c.polyline([(n + 1, m) for n, m in enumerate(MEAN[:N])], color="accent", width=1.2)
