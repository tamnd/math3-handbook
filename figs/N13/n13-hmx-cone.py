"""N13, Chapter 1, fig:hmx-cone. The Poisson extension of 1_[0,1] in a cone over the point 1/2.

u(y, t) = (1/pi)(arctan(y/t) + arctan((1 - y)/t)) is 1/pi times the angle under which (y, t) sees [0, 1]. So the set
u = s is the arc of a circle through (0, 0) and (1, 0) with the center (1/2, cot(pi s)/2) and the radius 1/(2 sin(pi s)).
In the cone |y - 1/2| < t the largest value at the height t is u(1/2, t), and the values go down to u(1/2 + t, t) at the
edge. At t = 1/4 these are 0.705 and 0.648. Both go to 1 for t -> 0.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = (0.25, 0.5, 0.75)


def u(y, t):
    return (math.atan(y / t) + math.atan((1 - y) / t)) / math.pi


def arc(s, n=120):
    k, r = 0.5 / math.tan(math.pi * s), 0.5 / math.sin(math.pi * s)
    a0 = math.atan2(-k, 0.5)
    return [(0.5 + r * math.cos(a0 + (math.pi - 2 * a0) * i / n), k + r * math.sin(a0 + (math.pi - 2 * a0) * i / n))
            for i in range(n + 1)]


for s in LEVELS:
    assert all(abs(u(y, t) - s) < 1e-9 for y, t in arc(s)[1:-1])


def top(t):
    return u(0.5, t)


def low(t):
    return u(0.5 + t, t)


for t in (0.01, 0.1, 0.25, 0.7, 1.2):
    vals = [u(0.5 + t * k / 500, t) for k in range(-500, 501)]
    assert abs(max(vals) - top(t)) < 1e-12 and abs(min(vals) - low(t)) < 1e-12
assert round(top(0.25), 3) == 0.705 and round(low(0.25), 3) == 0.648
assert low(1e-4) > 0.999

ALT = ("Two panels. Left: the half-plane above a line with the interval from 0 to 1 marked, a shaded cone with its "
       "tip at 1/2, and three circular arcs through 0 and 1 with the levels 1/4, 1/2 and 3/4. Right: two curves that "
       "fall from 1 at height 0, the largest value of u in the cone and the smallest one. They are close to each "
       "other only for small heights. At the height 1 the smallest value is a little more than half of the largest.")


@figure("n13-hmx-cone", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1, 1), alt=ALT)
def cone(left, right):
    h = 1.3
    left.region([(0.5, 0), (0.5 + h, h), (0.5 - h, h)], color="muted", k=0.8)
    left.segment((0.5, 0), (0.5 + h, h), color="muted", width=0.7, dash="dashed")
    left.segment((0.5, 0), (0.5 - h, h), color="muted", width=0.7, dash="dashed")
    left.axes(-0.95, 1.95, 0, h, xlabel="y", ylabel="", xticks=[0, 0.5, 1], xticklabels=["0", r"\tfrac12", "1"],
              yticks=[], over=0.12, zero="", origin=(-0.95, 0))
    left.label((-0.95, h + 0.12), "t", pos="left", size="footnotesize", gap=3)
    for s, tex in zip(LEVELS, (r"\tfrac14", r"\tfrac12", r"\tfrac34")):
        left.curve(arc(s), color="series3", width=1.1)
        left.label((0.5, max(t for _, t in arc(s))), tex, pos="above", size="scriptsize", color="series3", gap=2)
    left.segment((0, 0), (1, 0), color="ink", width=2.2)
    left.caption = r"the cone and the arcs $u = s$"
    right.axes(0, h, 0, 1.08, xlabel="t", ylabel="", xticks=[0.25, 0.5, 1], xticklabels=[r"\tfrac14", r"\tfrac12", "1"],
               yticks=[0.5, 1], yticklabels=[r"\tfrac12", "1"], over=0.06)
    right.function(top, 1e-4, h, color="series1", width=1.1)
    right.function(low, 1e-4, h, color="series2", width=1.1, dash="dashed")
    right.helper((0.25, 0), (0.25, top(0.25)))
    right.point((0.25, top(0.25)), color="series1", r=1.4)
    right.point((0.25, low(0.25)), color="series2", r=1.4)
    right.label((0.7, top(0.7)), r"\max u", pos="above right", size="scriptsize", color="series1", gap=2)
    right.label((0.62, low(0.62)), r"\min u", pos="below left", size="scriptsize", color="series2", gap=2)
    right.caption = r"$u$ in the cone at the height $t$"
