"""G7, Chapter 8, fig:cdiv-fibres. The fibres of t -> t^3 - 3t over -2, 0, 2 and infinity with the ramification indices.

The program finds the index of each point as the order of t^3 - 3t - q there, and checks that every fibre has the sum 3.
"""

import math

from mhb.figlib import WIDE, figure, style


def index(q, a):
    """The order of t^3 - 3t - q at a, from its derivatives."""
    d = [a**3 - 3 * a - q, 3 * a * a - 3, 6 * a, 6]
    return next(i for i, v in enumerate(d) if abs(v) > 1e-9)


R3 = math.sqrt(3)
FIBRES = {-2: [-2, 1], 0: [-R3, 0, R3], 2: [-1, 2]}
E = {q: [index(q, a) for a in f] for q, f in FIBRES.items()}
assert E == {-2: [1, 2], 0: [1, 1, 1], 2: [2, 1]} and all(sum(e) == 3 for e in E.values())
NAMES = {-2: "-2", 1: "1", -R3: r"-\sqrt{3}", 0: "0", R3: r"\sqrt{3}", -1: "-1", 2: "2"}
PLACE = {-1: ("above right", "below right"), 1: ("above left", "below left")}   # the turning points
INF = 5.6

ALT = ("A curve in the shape of an S over a horizontal line. Over 0 it has three points with the index 1. Over -2 and over "
       "2 there are two points, with the indices 1 and 2. Over infinity there is one point with the index 3.")


@figure("g7-cdiv-fibres", size=(WIDE * 0.85, 2.5), alt=ALT, aspect="auto")
def fibres(c):
    c.view(-4.9, 6.8, -4.1, 3.1)
    c.segment((-4.6, -3.2), (6.4, -3.2), color="ink", width=style.VECTOR)
    c.curve([(t**3 - 3 * t, t) for t in [-2.25 + 4.5 * i / 200 for i in range(201)]], color="ink")
    for q, f in FIBRES.items():
        c.segment((q, -3.2), (q, 2.6), color="muted", width=style.CONSTR, dash="dashed")
        c.point((q, -3.2), color="ink")
        c.label((q, -3.2), str(q), pos="below", size="footnotesize", gap=4)
        for a, e in zip(f, E[q]):
            c.point((q, a), color="accent")
            u, v = PLACE.get(a, ("above left", "below right"))
            c.label((q, a), NAMES[a], pos=u, size="tiny", gap=2.5)
            c.label((q, a), str(e), pos=v, size="footnotesize", gap=2.5, color="accent")
    c.segment((INF, -3.2), (INF, 2.6), color="muted", width=style.CONSTR, dash="dashed")
    c.point((INF, -3.2), color="ink")
    c.label((INF, -3.2), r"\infty", pos="below", size="footnotesize", gap=4)
    c.point((INF, 2.6), color="accent")
    c.label((INF, 2.6), r"\infty", pos="left", size="tiny", gap=4)
    c.label((INF, 2.6), "3", pos="right", size="footnotesize", gap=4, color="accent")
