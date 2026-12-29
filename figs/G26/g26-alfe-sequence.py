"""G26, Chapter 7, fig:alfe-sequence. The quermassintegrals of the box with sides 1, 2 and 3 are log-concave.

Steiner's formula for a box with sides a, b, c is abc + 2(ab + bc + ca) t + pi (a + b + c) t^2 + (4 pi / 3) t^3, so
W_0 = 6, W_1 = 22/3, W_2 = 2 pi and W_3 = 4 pi / 3. Panel (a): the four numbers as bars. Panel (b): the points
(j, log W_j) joined by a polyline. The program checks W_1^2 >= W_0 W_2 and W_2^2 >= W_1 W_3, so the slopes of the
polyline decrease.
"""

import math

from mhb.figlib import FULL, figure

a, b, c = 1, 2, 3
STEINER = [a * b * c, 2 * (a * b + b * c + c * a), math.pi * (a + b + c), 4 * math.pi / 3]
W = [STEINER[j] / math.comb(3, j) for j in range(4)]
assert math.isclose(W[0], 6) and math.isclose(W[1], 22 / 3)
assert math.isclose(W[2], 2 * math.pi) and math.isclose(W[3], 4 * math.pi / 3)
assert W[1] ** 2 >= W[0] * W[2] and W[2] ** 2 >= W[1] * W[3]
LOGS = [math.log(w) for w in W]
SLOPES = [LOGS[j + 1] - LOGS[j] for j in range(3)]
assert SLOPES[0] > SLOPES[1] > SLOPES[2]

ALT = ("Two panels. Left: four bars at j = 0, 1, 2, 3 with heights 6, about 7.33, about 6.28 and about 4.19. "
       "Right: the logarithms of these numbers, about 1.79, 1.99, 1.84 and 1.43, as four points joined by a polyline "
       "that bends downward at each inner point.")


@figure("g26-alfe-sequence", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.0), aspect="auto", alt=ALT)
def sequence(left, right):
    left.view(-0.8, 3.9, -1.2, 9.0)
    left.axes(-0.5, 3.5, 0, 8.2, xlabel="j", ylabel="W_j", xticks=(0, 1, 2, 3), yticks=(2, 4, 6, 8))
    for j, w in enumerate(W):
        left.region([(j - 0.28, 0), (j + 0.28, 0), (j + 0.28, w), (j - 0.28, w)], color="accent", k=0.5,
                    edge="accent")
    right.view(-0.8, 3.9, 1.12, 2.16)
    right.axes(-0.5, 3.5, 1.2, 2.05, xlabel="j", ylabel="\\log W_j", xticks=(0, 1, 2, 3),
               yticks=(1.4, 1.6, 1.8, 2.0), origin=(-0.5, 1.2))
    right.polyline([(j, v) for j, v in enumerate(LOGS)], color="accent")
    for j, v in enumerate(LOGS):
        right.point((j, v))
