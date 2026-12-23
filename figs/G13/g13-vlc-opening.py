"""G13, Chapter 6, fig:vlc-opening. The motion a(t) = t in three schemes with two, zero and one limits."""

from math import atan, cos, pi, sin

from mhb.figlib import FULL, figure

STEPS = [1.7, 1.15, 0.75, 0.45]
GAP = 5.6
on_circle = lambda t: (1.1 * sin(2 * atan(t / 2)), 1.1 - 1.1 * cos(2 * atan(t / 2)))
assert on_circle(0) == (0, 0)
assert all(a > b > 0 for a, b in zip(STEPS, STEPS[1:]))

ALT = ("Three pictures with a row of dots that come closer to a point. Left, a line whose origin is replaced by two filled points, "
       "one above the other. Middle, a line with an open circle at the origin. Right, a circle with the filled point 0 at the "
       "bottom and the point infinity at the top.")


@figure("g13-vlc-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    for x0 in (0, GAP):
        for s in (-1, 1):
            c.segment((x0 + s * 0.22, 0), (x0 + s * 2.2, 0), color="muted", width=0.9)
        for t in STEPS:
            c.point((x0 + t, 0), color="ink", r=1.9)
        c.arrow((x0 + 1.75, 0.45), (x0 + 0.6, 0.45), color="ink", width=0.8)
        c.label((x0 + 1.2, 0.45), "t \\to 0", pos="above", gap=4)
    c.point((0, 0.34), color="accent", r=2.6)
    c.point((0, -0.34), color="accent", r=2.6)
    c.label((0, 0.34), "o_1", pos="above", gap=5, color="accent")
    c.label((0, -0.34), "o_2", pos="below", gap=5, color="accent")
    c.point((GAP, 0), color="accent", hollow=True, r=2.6)
    x0 = 2 * GAP - 0.6
    c.circle((x0, 0.35), 1.1, color="muted", width=0.9)
    for t in STEPS:
        p = on_circle(t)
        c.point((x0 + p[0], p[1] - 0.75), color="ink", r=1.9)
    c.point((x0, -0.75), color="accent", r=2.6)
    c.label((x0, -0.75), "0", pos="below", gap=5, color="accent")
    c.point((x0, 1.45), color="muted", r=1.9)
    c.label((x0, 1.45), "\\infty", pos="above", gap=5)
