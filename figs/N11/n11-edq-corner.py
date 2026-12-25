"""N11, Chapter 4, fig:edq-corner. The function r^(2/3) sin(2 theta / 3) at a corner, and the gradient for four angles.

A level line s = c is r = (c / sin(2 theta / 3))^(3/2). The program checks that s is harmonic, with difference
quotients, and that the size of the gradient is (2/3) r^(-1/3).
"""

import math

from mhb.figlib import FULL, figure

OMEGA = 1.5 * math.pi
ANGLES = [(0.5, r"\omega = \tfrac{\pi}{2}"), (2 / 3, r"\tfrac{2\pi}{3}"), (1.5, r"\tfrac{3\pi}{2}"), (2.0, r"2\pi")]


def s(x, y):
    return math.hypot(x, y) ** (2 / 3) * math.sin(2 / 3 * (math.atan2(y, x) % (2 * math.pi)))


for X, Y in ((0.3, 0.4), (-0.5, 0.2), (-0.2, -0.6)):
    d = 1e-3
    lap = (s(X + d, Y) + s(X - d, Y) + s(X, Y + d) + s(X, Y - d) - 4 * s(X, Y)) / d ** 2
    size = math.hypot(s(X + d, Y) - s(X - d, Y), s(X, Y + d) - s(X, Y - d)) / (2 * d)
    assert abs(lap) < 1e-4 and abs(size - 2 / 3 * math.hypot(X, Y) ** (-1 / 3)) < 1e-4

ALT = ("(a) Three quarters of a disc; the lower right quarter is missing. Nine level lines go around the inner "
       "corner, and they are close together near it. (b) Four curves over r from 0 to 1. Two of them, for the angles"
       " 3 pi / 2 and 2 pi, go up without a bound at r = 0. The other two, for pi / 2 and 2 pi / 3, are 0 there.")


def level(c):
    lo = 1.5 * math.asin(c)
    ts = [lo + (OMEGA - 2 * lo) * i / 90 for i in range(91)]
    return [((c / math.sin(2 * t / 3)) ** 1.5 * math.cos(t), (c / math.sin(2 * t / 3)) ** 1.5 * math.sin(t))
            for t in ts]


@figure("n11-edq-corner", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=[1, 1.35], alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    ring = [(math.cos(OMEGA * i / 120), math.sin(OMEGA * i / 120)) for i in range(121)]
    one.polygon([(0, 0)] + ring, fill="light!35", color="muted", width=0.7, layer=1)
    for k in range(1, 10):
        one.path(level(k / 10), color="accent", width=0.9)
    one.path([(1, 0), (0, 0), (0, -1)], color="ink", width=1.6)
    one.label((0.5, 0), "s = 0", pos="below", size="footnotesize", gap=4)
    two.axes(0, 1, 0, 3, xlabel=None, ylabel=r"|\nabla s|", xticks=[0.5, 1], yticks=[1, 2, 3],
             xticklabels=[r"\tfrac12", "1"], over=0.1)
    two.label((0.75, 0), "r", pos="below", size="footnotesize", gap=3)
    for q, text in ANGLES:
        a = 1 / q
        lo = 0 if a > 1 else (a / 3) ** (1 / (1 - a))
        rs = [lo + (1 - lo) * (i / 80) ** 2 for i in range(81)]
        two.path([(r, a * r ** (a - 1)) for r in rs], color="accent" if a < 1 else "ink", width=1.3)
        up = 0.16 if a > 0.6 and a < 1 else -0.12 if a == 0.5 else 0
        two.label((1, a + up), text, pos="right", size="footnotesize", gap=3)
