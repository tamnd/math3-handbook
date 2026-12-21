"""P2, Chapter 6, fig:hyt-np-region (03-hyt-neyman-pearson.md). Level sets of the likelihood ratio for two
observations.

Under H0 the pair (x1, x2) is two draws from N(0, 1), under H1 two draws from N(0, 4). The ratio f1/f0 is
(1/4) exp(3 (x1^2 + x2^2) / 8), so its level sets are circles. The best test of size 0.05 rejects outside the circle
of radius r with r^2 = 5.991, the upper 0.05 point of chi-squared(2), which is -2 log 0.05. The program asserts this
and the power exp(-5.991/8) = 0.473 of the test.
"""

import math

from mhb.figlib import FULL, figure, style

R2 = -2 * math.log(0.05)
assert round(R2, 3) == 5.991
assert round(math.exp(-R2 / 8), 3) == 0.473
RAD = math.sqrt(R2)


def lr(r):
    return 0.25 * math.exp(3 * r * r / 8)


ALT = ("The plane of two observations x1 and x2 from -4 to 4. Concentric circles about the origin are level sets of the "
       "likelihood ratio. The disc of radius 2.45 is shaded and marked accept; the outside is marked reject.")


@figure("p2-hyt-np-region", size=(FULL, 2.6), aspect="equal", alt=ALT)
def np_region(a):
    a.axes(-4.2, 4.2, -4.2, 4.2, xlabel="x_1", ylabel="x_2", xticks=(), yticks=(), zero="", over=0.4, halo=True)
    pts = [(RAD * math.cos(2 * math.pi * i / 144), RAD * math.sin(2 * math.pi * i / 144)) for i in range(144)]
    a.region(pts, color="accent", k=style.REGION)
    for r in (1.0, 2.0, 3.0, 3.8):
        a.circle((0, 0), r, color="muted", width=style.CONSTR, dash="dashed")
    a.circle((0, 0), RAD, color="accent", width=style.CURVE)
    a.label((0.7, 1.35), r"\text{accept}", pos="center", size="footnotesize", halo=True)
    a.label((3.2, -3.4), r"\text{reject}", pos="center", size="footnotesize", color="accent", halo=True)
    a.label((RAD * 0.71, RAD * 0.71), "r = 2.45", pos="right", size="footnotesize", color="accent", halo=True)
