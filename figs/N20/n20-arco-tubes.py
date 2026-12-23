"""N20, Chapter 3, fig:arco-tubes. A region with a slot, the level lines of its distance, and their length.

F is the rectangle [0, 3] x [0, 2] without (1, 2) x (1/2, 2]. The program writes the level lines as chains of segments and arcs,
checks with the distance function that all their points have the distance r, and compares the lengths with the formula
13 + (3 pi - 4) r for r < 1/2 and 9 + 2 pi r + 2 r arcsin(1/(2r)) for r > 1/2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

F = [(0, 0), (3, 0), (3, 2), (2, 2), (2, 0.5), (1, 0.5), (1, 2), (0, 2)]


def dist(x, y):
    def box(a, b, c, d):
        return math.hypot(max(0, a - x, x - b), max(0, c - y, y - d))
    return min(box(0, 3, 0, 0.5), box(0, 1, 0, 2), box(2, 3, 0, 2))


def arc(cx, cy, r, a0, a1, n=61):
    a = np.radians(np.linspace(a0, a1, n))
    return [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in a]


def line(r):
    """The level line of dist, as a closed chain that begins at the lower left."""
    low = arc(0, 0, r, 180, 270) + arc(3, 0, r, 270, 360) + arc(3, 2, r, 0, 90)
    if r < 0.5:
        slot = arc(2, 2, r, 90, 180) + [(2 - r, 0.5 + r), (1 + r, 0.5 + r)] + arc(1, 2, r, 0, 90)
    else:
        a = math.degrees(math.acos(1 / (2 * r)))
        slot = arc(2, 2, r, 90, 180 - a) + arc(1, 2, r, a, 90)
    return low + slot + arc(0, 2, r, 90, 180)


def length(r):
    if r < 0.5:
        return 13 + (3 * math.pi - 4) * r
    return 9 + 2 * math.pi * r + 2 * r * math.asin(1 / (2 * r))


for r in (0.25, 0.4, 0.51, 1.0):
    p = np.array(line(r))
    assert all(math.isclose(dist(*q), r) for q in p)
    assert math.isclose(float(np.linalg.norm(p - np.roll(p, 1, axis=0), axis=1).sum()), length(r), rel_tol=1e-4)
LEFT, RIGHT, MID = 11 + 1.5 * math.pi, 9 + 1.5 * math.pi, 10 + 1.5 * math.pi
assert math.isclose(length(0.5 - 1e-12), LEFT) and math.isclose(length(0.5), RIGHT)
assert math.isclose(dist(1.5, 1), 0.5) and math.isclose(dist(1.5, 2), 0.5) and dist(1.5, 0.9) < 0.5
ALT = ("Two panels. (a) A shaded region in the shape of a letter U with a narrow slot, and three level lines of the distance. "
       "The inner one goes down into the slot. The middle one has a vertical segment in the middle of the slot. The outer one "
       "has only a dent above the slot. (b) A graph that rises from 13, jumps down by 2 at one half and rises again. "
       "The value at one half is marked in the middle of the jump.")


@figure("n20-arco-tubes", size=(FULL * 0.95, 2.6), panels=2, share=False, alt=ALT)
def draw(one, two):
    one.region(F, color="accent", k=0.6, edge="ink", width=0.8)
    for r, dash in ((0.25, "solid"), (0.5, "solid"), (1.0, "solid")):
        one.path(line(r), closed=True, color="accent", width=1.0, dash=dash)
    one.segment((1.5, 1), (1.5, 2), color="accent", width=1.0)
    one.label((0.5, 1), "F", pos="center")
    one.label((1.5, -1), "1", pos="below", size="footnotesize", gap=3)
    one.label((4, 1), "d = 1", pos="right", size="footnotesize", gap=3)
    sx, sy = 4.0, 0.62

    def at(r, v):
        return (sx * r, sy * (v - 12))
    ticks = (13, 14, 15, 16, 17, 18)
    two.axes(0, sx * 1.25, 0, sy * 6, xlabel="r", ylabel="P(r)", xticks=[sx * r for r in (0.25, 0.5, 0.75, 1, 1.25)],
             xticklabels=[r"\frac14", r"\frac12", r"\frac34", "1", r"\frac54"], yticks=[sy * (v - 12) for v in ticks],
             yticklabels=[str(v) for v in ticks], over=0.35)
    two.label((0, 0), "12", pos="left", size="footnotesize", gap=4)
    two.segment(at(0.5, 12), at(0.5, LEFT), color="muted", width=0.5, dash="dashed")
    two.curve([at(0, 13), at(0.5, LEFT)])
    two.curve([at(r, length(r)) for r in np.linspace(0.5, 1.25, 121)])
    two.point(at(0.5, LEFT), hollow=True, color="accent", r=2)
    two.point(at(0.5, RIGHT), hollow=True, color="accent", r=2)
    two.point(at(0.5, MID), r=2)
