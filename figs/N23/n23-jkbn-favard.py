"""N23, Chapter 13, fig:jkbn-favard. The triangle wave with slope +-1 and period 2 pi/3, for which 0 is a best approximation in T_2.

The program checks the values +-pi/6 with alternate signs at the 6 marked points.
"""

import math

from mhb.figlib import figure

H = math.pi / 6


def f(t):
    s = math.fmod(t, 4 * H)
    return s - H if s <= 2 * H else 3 * H - s


XS = [2 * H * j for j in range(6)]
for _j, _x in enumerate(XS):
    assert abs(f(_x + 1e-12) - (-1) ** (_j + 1) * H) < 1e-9
assert abs(H - 0.5236) < 1e-4

ALT = ("A zigzag line over t from 0 to 2 pi with three periods. It rises and falls between two level lines at minus pi over 6 and pi "
       "over 6. Six dots mark the three lowest points at 0, 2 pi over 3 and 4 pi over 3 and the three highest points between them.")


@figure("n23-jkbn-favard", size=(4.77, 1.9), aspect="auto", alt=ALT)
def favard(c):
    c.axes(0, 6.4, -0.72, 0.68, xlabel="t", ylabel="", xticks=[(0, "0"), (2 * math.pi / 3, r"\frac{2\pi}{3}"), (4 * math.pi / 3,
           r"\frac{4\pi}{3}"), (2 * math.pi, r"2\pi")], yticks=[(-H, r"-\frac{\pi}{6}"), (0, "0"), (H, r"\frac{\pi}{6}")],
           over=0.06, zero="", origin=(0, -0.72))
    c.segment((0, 0), (6.4, 0), color="muted", width=0.4)
    for s in (-1, 1):
        c.segment((0, s * H), (2 * math.pi, s * H), color="muted", width=0.4)
    c.path([(2 * H * j, (-1) ** (j + 1) * H) for j in range(7)], color="series1", width=1.3)
    c.points([(x, (-1) ** (j + 1) * H) for j, x in enumerate(XS)], color="series1", r=2.0)
