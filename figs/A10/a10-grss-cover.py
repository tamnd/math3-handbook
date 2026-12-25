"""A10, Chapter 10, fig:grss-cover. Three arcs that cover a circle, and the triangle of their intersections."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

CENTER, HALF = (90, 210, 330), 80


def on(k, deg):
    return abs((deg - CENTER[k] + 180) % 360 - 180) < HALF


HITS = [sum(on(k, d) for k in range(3)) for d in range(360)]
assert min(HITS) == 1 and max(HITS) == 2
assert sum(HITS[d] == 2 and HITS[d - 1] == 1 for d in range(360)) == 3  # three overlaps, each one arc

ALT = ("Left: a circle with three arcs beside it, U 0 at the top, U 1 at the lower left and U 2 at the lower right. Each two "
       "arcs overlap in a short piece, and no point is in all three. The three pieces are marked on the circle in color. "
       "Right: a triangle that is not filled. Its corners have the names U 0, U 1 and U 2, and its colored sides have the "
       "names U 01, U 02 and U 12.")
R = 1.35


def arc(r, a, b):
    return [(r * cos(pi * (a + (b - a) * s / 60) / 180), r * sin(pi * (a + (b - a) * s / 60) / 180)) for s in range(61)]


@figure("a10-grss-cover", size=(FULL, 2.6), alt=ALT)
def cover(c):
    c.path(arc(R, 0, 360), color="muted", width=0.7, closed=True)
    for k, r in enumerate((R + 0.18, R + 0.32, R + 0.46)):
        c.path(arc(r, CENTER[k] - HALF, CENTER[k] + HALF), width=1.3)
        t = CENTER[k] * pi / 180
        c.label(((r + 0.12) * cos(t), (r + 0.12) * sin(t)), f"U_{k}", pos=CENTER[k])
    for k in range(3):
        mid = CENTER[k] + 60
        c.path(arc(R, mid - 20, mid + 20), color="accent", width=2.4)
    ox, L = 6.4, 1.6
    P = [(ox + L * cos(d * pi / 180), -0.25 + L * sin(d * pi / 180)) for d in CENTER]
    for i, j, pos in ((0, 1, "above left"), (0, 2, "above right"), (1, 2, "below")):
        c.segment(P[i], P[j], color="accent", width=1.6)
        c.label(((P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2), f"U_{{{i}{j}}}", pos=pos, color="accent", size="small")
    for k in range(3):
        c.point(P[k], f"U_{k}", pos=CENTER[k], r=2.6)
