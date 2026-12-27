"""N23, Chapter 6, fig:sdpt-fresnel. cos(100 t^2) and its integral from 0 to u.

The program computes the integral with the rule of Simpson and checks the numbers of the text: the value at 1 is 0.0601125, the level is
0.0626657, the first maximum is at sqrt(pi/200), and the distance from the level is at most 1/(100 u).
"""

import math

from mhb.figlib import FULL, figure

M = 2000
H = 1 / M


def f(t):
    return math.cos(100 * t * t)


TABLE = [(0.0, 0.0)]
for _k in range(M):
    _a = _k * H
    TABLE.append((_a + H, TABLE[-1][1] + H / 6 * (f(_a) + 4 * f(_a + H / 2) + f(_a + H))))
LEVEL = 0.5 * math.sqrt(math.pi / 200)
assert abs(TABLE[-1][1] - 0.0601125) < 1e-7 and abs(LEVEL - 0.0626657) < 1e-7
assert all(abs(v - LEVEL) <= 1 / (100 * u) for u, v in TABLE[1:])
TOP = max(TABLE, key=lambda p: p[1])
assert abs(TOP[0] - math.sqrt(math.pi / 200)) < H

ALT = ("Left: a wave between -1 and 1 on the interval from 0 to 1. It begins flat at the value 1, and then its arches become "
       "narrower and narrower. Right: a curve that rises from 0 to a maximum near 0.098 at u = 0.125 and then swings "
       "around a dashed horizontal level with smaller and smaller swings.")


@figure("n23-sdpt-fresnel", size=(FULL * 0.95, 2.1), aspect="auto", alt=ALT, panels=2)
def fresnel(left, right):
    left.axes(0, 1, -1.05, 1.05, xlabel="t", ylabel="", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], over=0.05, zero="",
              origin=(0, -1.05))
    left.segment((0, 0), (1, 0), color="muted", width=0.5)
    left.path([(math.sqrt(k / 1000), math.cos(k / 10)) for k in range(1001)], color="series1", width=0.9)
    right.axes(0, 1, 0, 0.105, xlabel="u", ylabel="", xticks=[0, 0.5, 1], yticks=[0.05, 0.1], over=0.05, zero="")
    right.segment((0, LEVEL), (1, LEVEL), color="ink", width=0.7, dash="dashed")
    right.path(TABLE[::4], color="series2", width=1.1)
