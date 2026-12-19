"""S24, Chapter 7, fig:plr-cardioid (03-plr-curves.md).

(a) The cardioid r = 1 + cos theta with its points at theta = 0, pi/4, ..., 7 pi/4. (b) A wheel of radius 1 rolls
around the fixed wheel of radius 1 about the origin; at the turn t its centre is (2 cos t, 2 sin t) and its rim point is
P = (2 cos t - cos 2t, 2 sin t - sin 2t), at the distance 2(1 - cos t) from Q = (1, 0) in the direction t. Drawn at
t = 2.4.
"""
import math

from mhb.figlib import WIDE, figure


def card(t):
    r = 1 + math.cos(t)
    return (r * math.cos(t), r * math.sin(t))


def roll(t):
    return (2 * math.cos(t) - math.cos(2 * t), 2 * math.sin(t) - math.sin(2 * t))


T = 2.4
P = roll(T)
Q = (1.0, 0.0)
d = 2 * (1 - math.cos(T))
assert abs(P[0] - (1 + d * math.cos(T))) < 1e-12 and abs(P[1] - d * math.sin(T)) < 1e-12

ALT = ("Two panels. Panel a: axes with a heart-shaped curve that has its sharp point at the pole and its widest point "
       "at (2, 0), with eight marked points. Panel b: a fixed circle about the origin and a second circle of the same "
       "size touching it on the upper left. A point P on the second circle lies on a heart-shaped curve with its "
       "sharp point at Q = (1, 0). A segment joins Q to P, and the angle t at Q is marked.")


@figure("s24-plr-cardioid", size=(WIDE, 2.3), panels=2, aspect="equal", alt=ALT)
def cardioid(a, b):
    n = 400
    a.axes(-0.6, 2.6, -1.5, 1.5, xticks=(1, 2), yticks=(-1, 1), zero="", xticklabels=("1", ""),
           yticklabels=("", ""))
    # The curve meets the ticks at 2 and at -1 and 1 on the y axis: set those labels to the side.
    a.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 1), "1", pos="above left", size="footnotesize", gap=2.6)
    a.label((0, -1), "-1", pos="below left", size="footnotesize", gap=2.6)
    a.curve([card(2 * math.pi * i / n) for i in range(n + 1)])
    for j in range(8):
        a.point(card(j * math.pi / 4), r=1.4)
    a.caption = r"$r = 1 + \cos\theta$"
    b.axes(-3.4, 1.6, -2.7, 2.7, xticks=(), yticks=(), zero="", xlabel="", ylabel="")
    b.curve([roll(2 * math.pi * i / n) for i in range(n + 1)])
    b.circle((0, 0), 1, color="ink")
    C = (2 * math.cos(T), 2 * math.sin(T))
    b.circle(C, 1, color="muted")
    b.helper(C, P)
    b.segment(Q, P, color="ink")
    b.helper(Q, (1.6, 0))
    b.angle(Q, (2, 0), P, label="t", r=10)
    b.point(Q, "Q", pos="below left")
    b.point(P, "P", pos="above left", color="accent")
    b.caption = r"$r = 2(1 - \cos\theta)$ about $Q$"
