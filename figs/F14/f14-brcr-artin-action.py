"""F14, Chapter 5, fig:brcr-artin-action. The action of s_1 on three loops, seen from above.

A loop is given by the way from the base point to a small circle. The program reads the word of each loop from its
crossings with the rays that go up from the three places, and compares it with the action of s_1.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

from _braids14 import artin, reduce

PLACES = [(0.0, 0.0), (1.5, 0.0), (3.0, 0.0)]
BASE = (1.5, -2.3)
R = 0.36


def smooth(pts, n: int = 24):
    """A curve through pts (Catmull-Rom), with straight ends."""
    p = [np.asarray(q, float) for q in pts]
    p = [2 * p[0] - p[1], *p, 2 * p[-1] - p[-2]]
    out = [p[1]]
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, n)[1:]:
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return out


def loop(way, place):
    """The way to the circle round a place, the circle in the direction of a clock, and the way back."""
    x, y = PLACES[place]
    end = way[-1]
    start = np.arctan2(end[1] - y, end[0] - x)
    circle = [(x + R * np.cos(start - t), y + R * np.sin(start - t)) for t in np.linspace(0, 2 * np.pi, 80)]
    return [*way, *circle, *reversed(way)]


def word(path):
    """The loop in the free group: x_i for a crossing of the ray above the place i from left to right."""
    out = []
    for p, q in zip(path, path[1:]):
        for i, (x, y) in enumerate(PLACES, 1):
            if (p[0] < x) != (q[0] < x):
                h = p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])
                if h > y:
                    out.append(i if q[0] > p[0] else -i)
    return reduce(out)


OLD = [([BASE, (0.75, -1.15), (0.2, -0.36 * 0.83)], 0), ([BASE, (1.5, -R)], 1), ([BASE, (2.25, -1.15), (2.8, -0.36 * 0.83)], 2)]
NEW = [([BASE, (1.5, -R)], 1),
       ([BASE, (2.0, -1.2), (2.2, 0.0), (1.5, 0.75), (0.75, 0.45), (R * 0.9, R * 0.44)], 0),
       ([BASE, (2.35, -1.25), (2.8, -0.36 * 0.83)], 2)]
WAYS = [[(smooth(way), k) for way, k in part] for part in (OLD, NEW)]
assert [word(loop(w, k)) for w, k in WAYS[0]] == [[1], [2], [3]]
assert [word(loop(w, k)) for w, k in WAYS[1]] == artin([1], 3) == [[2], [-2, 1, 2], [3]]

ALT = ("Two pictures of a plane with three places in a row and a base point below. Left: three loops start at the base "
       "point, and the loop x_i goes in a straight line to the place i and round it. Two bent arrows show "
       "that the points 1 and 2 change places, and point 1 passes below, on the side of the base point. Right: the loop "
       "x_1 goes straight up and round the second place. The loop x_2 goes up on the right of the second place, then "
       "above it to the left, and round the first place. The loop x_3 goes round the third place.")


@figure("f14-brcr-artin-action", size=(FULL, 2.3), alt=ALT)
def artin_action(a):
    look = [("accent", "solid"), ("ink", "solid"), ("muted", "solid")]
    for part, x0 in ((0, 0.0), (1, 5.2)):
        at = lambda p: (x0 + p[0], p[1])
        for (way, k), (color, dash) in zip(WAYS[part], look):
            a.path([at(p) for p in way], color=color, width=style.CURVE, dash=dash)
            a.circle(at(PLACES[k]), R, color=color, width=style.CURVE)
        for p in PLACES:
            a.point(at(p))
        a.point(at(BASE), r=2.4)
    names = [[(-0.55, 0.0), (2.05, 0.25), (3.6, 0.0)], [(1.13, -1.2), (0.0, 0.62), (3.6, 0.0)]]
    for part, x0 in ((0, 0.0), (1, 5.2)):
        for i, p in enumerate(names[part], 1):
            a.label((x0 + p[0], p[1]), f"x_{i}", pos="center", size="small", color=look[i - 1][0])
    under = [(0.42, -0.42), (0.75, -0.56), (1.08, -0.42)]
    over = [(1.12, 0.42), (0.75, 0.62), (0.38, 0.42)]
    for bow in (under, over):
        a.path(smooth(bow), color="ink", width=style.VECTOR, arrow="->")
    a.arrow((3.95, -1.0), (4.75, -1.0))
    a.label((4.35, -0.75), "s_1", pos="center", size="small")
