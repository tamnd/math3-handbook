"""N24, Chapter 4, fig:abeq-radial. A radial function in the plane, its profile f(r) and its line transform F(p).

f(r) = (1 - r^2)^2 (1 + 4 r^2), and F(p) = (16/3)(1 - p^2)^(5/2) - (128/35)(1 - p^2)^(7/2). The program checks F with a
sum along the line, and that f is largest at r = 1/sqrt(6).
"""

import math

from mhb.figlib import FULL, figure, tint

P, TILT = 0.45, 25.0
RINGS = 25


def f(r):
    return (1 - r * r) ** 2 * (1 + 4 * r * r) if r < 1 else 0.0


def F(p):
    w = max(0.0, 1 - p * p)
    return 16 / 3 * w ** 2.5 - 128 / 35 * w ** 3.5


for _p in (0.0, P, 0.8):
    _b, _n = math.sqrt(1 - _p * _p), 4000
    _s = sum(f(math.hypot(_p, (2 * i + 1 - _n) / _n * _b)) for i in range(_n)) * 2 * _b / _n
    assert abs(_s - F(_p)) < 1e-6
TOP = f(1 / math.sqrt(6))
assert all(f(i / 500) <= TOP + 1e-12 for i in range(501)) and abs(TOP - 1.157) < 1e-3

ALT = ("Left: a disc with rings of different darkness. The darkest ring lies at less than half of the radius, the "
       "center is a little lighter and the edge is almost white. A straight line crosses the disc, and a short segment "
       "of length p goes from the center to it at a right angle. Middle: the profile f starts at 1, rises to 1.16 and "
       "falls to 0 at r = 1. Right: the transform F falls from 1.68 at p = 0 to 0 at p = 1, with a dot at the p of "
       "the line.")


@figure("n24-abeq-radial", size=(FULL * 0.9, 1.85), panels=3, share=False, ratios=(1.05, 1, 1), aspect="auto",
        alt=ALT)
def radial(a, b, c):
    a.aspect = "equal"
    for i in range(RINGS, 0, -1):
        v = f((i - 0.5) / RINGS) / TOP
        a.circle((0, 0), i / RINGS, color=None, fill=tint("series1", 1 - 0.72 * v), layer=1)
    t = math.radians(TILT)
    foot = (P * math.cos(t), P * math.sin(t))
    along = (-math.sin(t), math.cos(t))
    ends = [(foot[0] + s * along[0], foot[1] + s * along[1]) for s in (-1.12, 1.12)]
    a.segment(*ends, color="series2", width=1.3)
    a.segment((0, 0), foot, color="ink", width=0.8)
    a.right_angle(foot, ends[1], (0, 0), s=4.0)
    a.point((0, 0), color="ink", r=1.6)
    a.label((foot[0] / 2, foot[1] / 2), "p", pos="below", size="footnotesize", gap=2.5)
    b.axes(0, 1.08, 0, 1.25, xlabel="r", ylabel="f", xticks=[0.5, 1], xticklabels=["0.5", "1"], yticks=[1], over=0.05)
    b.function(f, 0, 1, n=160, color="series1", width=1.4)
    c.axes(0, 1.08, 0, 1.85, xlabel="p", ylabel="F", xticks=[P, 1], xticklabels=["p", "1"], yticks=[1], over=0.07)
    c.helper((P, 0), (P, F(P)))
    c.function(F, 0, 1, n=160, color="series2", width=1.4)
    c.point((P, F(P)), color="series2", r=2.2)
