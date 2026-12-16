"""C1, Chapter 3, fig:itp-hermite. A cubic Hermite piece with its values and slopes at the two ends.

The cubic p on [0, 1] with p(0) = 0.2, p'(0) = 1.5, p(1) = 0.8 and p'(1) = -1 is built from the confluent divided
differences of Section 3.6, on the points 0, 0, 1, 1. The program checks the four conditions in exact fractions and
draws p with a short tangent segment at each end.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

Z = [Fr(0), Fr(0), Fr(1), Fr(1)]
Y0, D0, Y1, D1 = Fr(1, 5), Fr(3, 2), Fr(4, 5), Fr(-1)
f01 = Y1 - Y0                                # f[0, 1]
C = [Y0, D0, (f01 - D0) / 1, ((D1 - f01) - (f01 - D0)) / 1]   # f[0], f[0,0], f[0,0,1], f[0,0,1,1]


def p(t):
    return C[0] + C[1] * (t - Z[0]) + C[2] * (t - Z[0]) * (t - Z[1]) + C[3] * (t - Z[0]) * (t - Z[1]) * (t - Z[2])


def dp(t):
    return C[1] + 2 * C[2] * t + C[3] * (3 * t * t - 2 * t)      # the derivative of the Newton form on 0, 0, 1


assert p(Fr(0)) == Y0 and p(Fr(1)) == Y1 and dp(Fr(0)) == D0 and dp(Fr(1)) == D1
assert C == [Fr(1, 5), Fr(3, 2), Fr(-9, 10), Fr(-7, 10)]

ALT = ("A plot over x from 0 to 1 of a cubic curve that starts at height 0.2 rising steeply, climbs to a top near 0.92 "
       "and comes down to height 0.8 at x = 1, where it falls. Short dashed tangent segments at both ends show the "
       "slopes 1.5 and -1 that the cubic takes there.")


@figure("c1-itp-hermite", size=(FULL * 0.7, 1.8), aspect="auto", alt=ALT)
def herm(c):
    c.axes(0, 1, 0, 1.1, xlabel="x", ylabel="", xticks=[0, 1], yticks=[0.5, 1], origin=(0, 0), zero="0", over=0.08)
    ts = [k / 100 for k in range(101)]
    c.curve([(t, float(p(Fr(t)))) for t in ts], color="accent", width=style.CURVE)
    for x, y, s in [(0, Y0, D0), (1, Y1, D1)]:
        c.segment((x - 0.15, float(y - s * Fr(15, 100))), (x + 0.15, float(y + s * Fr(15, 100))), color="ink",
                  width=style.VECTOR, dash="dashed")
        c.point((x, float(y)), r=1.6)
    c.label((0.02, 0.2), r"p(0) = 0.2,\ p'(0) = 1.5", pos="right", size="footnotesize")
    c.label((0.98, 0.8), r"p(1) = 0.8,\ p'(1) = -1", pos="below left", size="footnotesize")
    c.view(-0.25, 1.25, -0.15, 1.2)
