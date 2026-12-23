"""N16, Chapter 11, fig:fmr-kronecker. The pairs (x, t) with x, x + t and x + 2t in A = [0, 0.1), and the numbers
c(n alpha) for alpha = sqrt(2) - 1 and n = 1, ..., 200 (the first 200 times, fixed before the run).

The program asserts the area 0.005 by the formula for polygons, that the parallelogram is the right set on a grid of
points, and that the width of the row of t is c(t).
"""

import math

from mhb.figlib import FULL, figure, tint

ALPHA = math.sqrt(2) - 1
D = 0.1
Q = [(0.0, 0.0), (0.1, -0.05), (0.1, 0.0), (0.0, 0.05)]
AREA = abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(Q, Q[1:] + Q[:1]))) / 2
assert abs(AREA - 0.005) < 1e-12


def c(t):
    return max(0.0, D - 2 * abs(t - round(t)))


for i in range(40):                     # cell centers, so no point is on the boundary
    x = (i + 0.5) / 400
    for j in range(-200, 200):
        t = (j + 0.4) / 400
        inside = all(0 <= (x + k * t) % 1 < D for k in range(3))
        assert inside == (-x / 2 < t < (D - x) / 2)
for j in range(-9, 10):                 # the row of t goes from x = max(0, -2t) to x = min(0.1, 0.1 - 2t)
    t = j / 200
    assert abs(min(D, D - 2 * t) - max(0.0, -2 * t) - c(t)) < 1e-12
VALUES = []
for n in range(1, 201):
    t = n * ALPHA - round(n * ALPHA)
    VALUES.append((t, c(t)))
HIT = sum(v > 0 for _, v in VALUES)
assert abs(HIT / 200 - 0.1) < 0.02       # c is positive on an arc of length 0.1

ALT = ("Left, a shaded parallelogram in the plane of x from 0 to 0.1 and t from -0.05 to 0.05, with a horizontal row "
       "marked in it. Right, dots over the values of t from -0.5 to 0.5. Most are at the height 0. The dots with t "
       "between -0.05 and 0.05 are on a narrow roof with the top 0.1 at t = 0.")


@figure("n16-fmr-kronecker", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def kronecker(left, right):
    left.polygon(Q, fill=tint("accent", 0.75), color="accent", width=0.9)
    left.axes(0, 0.115, -0.06, 0.06, xlabel="x", ylabel="t", xticks=[], xticklabels=[], yticks=[-0.05, 0.05],
              yticklabels=["-0.05", "0.05"], zero="0", over=0.0)
    t = 0.02
    left.segment((0, t), (D - 2 * t, t), color="ink", width=1.3)
    left.label((D - 2 * t, t), "c(t)", pos="above right", size="footnotesize", gap=5)
    left.label((D, 0), "0.1", pos="above", size="footnotesize", gap=5)
    right.axes(-0.55, 0.55, 0, 0.115, xlabel="t", ylabel="c(t)", xticks=[-0.5, 0.5], xticklabels=["-0.5", "0.5"],
               yticks=[0.1], yticklabels=["0.1"], over=0.0)
    for t, v in VALUES:
        if v > 0:
            right.segment((t, 0), (t, v), color="accent", width=0.5)
        right.point((t, v), color="accent", r=1.1)
