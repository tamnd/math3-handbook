"""D11, Chapter 10, fig:cgeo-opening. The windmill of IMO 2011, Problem 2, at three moments.

Seven points, no three on a line. Left: the line turns clockwise about the pivot P and has three points on each
side. Middle: the line has turned until it meets the point Q. Right: Q is the new pivot, and the line turns on about
Q; it still has three points on each side. The method: the program runs the windmill with exact turns from the start,
checks that no three points are on a line, that each side holds three points before and after the change of pivot,
and that a full turn of the line uses all seven points as pivots.
"""

import itertools
import math

from mhb.figlib import FULL, figure

PTS = [(0.0, 0.0), (2.2, 1.0), (1.5, 1.5), (-1.1, 1.2), (-1.9, -0.3), (-0.1, -1.8), (1.5, -1.0)]
for a, b, c in itertools.combinations(PTS, 3):
    assert abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) > 0.05


def left(p, th):
    dx, dy = math.cos(th), math.sin(th)
    o = PTS[p]
    return sum(1 for i, a in enumerate(PTS) if i != p and dx * (a[1] - o[1]) - dy * (a[0] - o[0]) > 0)


def step(p, th):
    best, nxt = 10.0, None
    for i, a in enumerate(PTS):
        if i == p:
            continue
        phi = math.atan2(a[1] - PTS[p][1], a[0] - PTS[p][0])
        d = (th - phi) % math.pi
        if d < 1e-12:
            d += math.pi
        if d < best:
            best, nxt = d, i
    return nxt, best


START, TH0 = 0, math.radians(305)
assert left(START, TH0) == 3
Q, D = step(START, TH0)
assert left(START, TH0 - D / 2) == 3 and left(Q, TH0 - D - 0.2 * step(Q, TH0 - D)[1]) == 3
p, th, used, turned = START, TH0, {START}, 0.0
while turned < 2 * math.pi:
    q, d = step(p, th)
    p, th, turned = q, th - d, turned + d
    used.add(p)
assert used == set(range(7))
D2 = step(Q, TH0 - D)[1]
assert D > math.radians(35) and D2 > math.radians(20)
MOMENTS = [(START, TH0, "P"), (START, TH0 - D, "P"), (Q, TH0 - D - 0.6 * D2, "Q")]

ALT = ("Three panels with the same seven dots. In each a long line passes through one dot, the pivot, with three dots "
       "on each side. Left: the line passes through the pivot P. Middle: the line has turned clockwise and now passes "
       "through P and a second dot Q. Right: the line passes through Q only, turned a little further.")


@figure("d11-cgeo-opening", size=(FULL, 2.0), panels=3, alt=ALT)
def opening(*cs):
    for c, (piv, ang, _) in zip(cs, MOMENTS):
        c.view(-2.5, 2.6, -2.3, 2.4)
        o = PTS[piv]
        u = (math.cos(ang), math.sin(ang))
        c.segment((o[0] - 5 * u[0], o[1] - 5 * u[1]), (o[0] + 5 * u[0], o[1] + 5 * u[1]), color="accent", width=1.2)
        for i, a in enumerate(PTS):
            c.point(a, r=2.6 if i == piv else 1.8, color="ink")
        c.label(PTS[START], "P", pos="below left")
        c.label(PTS[Q], "Q", pos="right")
