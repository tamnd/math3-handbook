"""F13, Chapter 9, fig:barm-induction. From 0 to 37 with steps of one, and with one step for each binary digit.
"""

import math

from mhb.figlib import FULL, figure

GOAL = 37
DIGITS = f"{GOAL:b}"
CHAIN = [GOAL >> (len(DIGITS) - u) for u in range(len(DIGITS) + 1)]
assert DIGITS == "100101" and CHAIN == [0, 1, 2, 4, 9, 18, 37]

HI = 2.35
ALT = ("Two horizontal lines, one above the other, both from 0 to 37 in the same scale. Over the upper line are 37 small arcs of equal width, one for "
       "each step from a number to the next one. Over the lower line are six arcs that get wider toward the right. They join 0, 1, 2, 4, 9, 18 and 37. "
       "The digits 1, 0, 0, 1, 0 and 1 of the six steps stand above the arcs from the left to the right.")


@figure("f13-barm-induction", size=(FULL, HI), alt=ALT)
def induction(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, u = 0.4, (W - 0.8) / GOAL

    def hop(a, b, y, top, **kw):
        pts = [(x0 + u * (a + (b - a) * (1 - math.cos(t)) / 2), y + top * math.sin(t)) for t in (math.pi * k / 40 for k in range(41))]
        c.polyline(pts, **kw)
        return pts[20]

    y = H - 0.95
    c.text((x0, y + 0.72), "37 steps, each one adds one", pos="right", size="footnotesize", color="muted", gap=0)
    c.segment((x0, y), (x0 + u * GOAL, y), width=0.5)
    for k in range(GOAL):
        hop(k, k + 1, y, 0.28, color="ink", width=0.7)
    for k in range(GOAL + 1):
        c.point((x0 + u * k, y), r=1.0)
    for k in (0, 10, 20, 30, GOAL):
        c.label((x0 + u * k, y - 0.3), str(k), pos="center", size="footnotesize")
    y = 0.75
    c.text((x0, y + 2.1), "6 steps, one for each digit", pos="right", size="footnotesize", color="muted", gap=0)
    c.segment((x0, y), (x0 + u * GOAL, y), width=0.5)
    for a, b, d in zip(CHAIN, CHAIN[1:], DIGITS):
        assert b == 2 * a + int(d)
        top = 0.35 + 0.06 * (b - a)
        x, v = hop(a, b, y, top, color="accent", width=1.1)
        c.label((x, v + 0.22), d, pos="center", size="footnotesize", color="accent")
    for k in CHAIN:
        c.point((x0 + u * k, y), color="accent", r=1.8)
        c.label((x0 + u * k, y - 0.3), str(k), pos="center", size="footnotesize")
