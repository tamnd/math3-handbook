"""A15, Chapter 2, fig:pgrp-basis. The seven maximal subgroups of a 2-group with three generators, as lines of seven points."""

import math
from itertools import combinations

from mhb.figlib import WIDE, figure

VEC = {"x": 1, "y": 2, "z": 4, "xy": 3, "xz": 5, "yz": 6, "xyz": 7}
LINES = {frozenset(t) for t in combinations(VEC, 3) if VEC[t[0]] ^ VEC[t[1]] ^ VEC[t[2]] == 0}
assert len(LINES) == 7 and all(sum(a in ln and b in ln for ln in LINES) == 1 for a, b in combinations(VEC, 2))
CIRCLE = frozenset(["xy", "xz", "yz"])
assert CIRCLE in LINES
H = math.sqrt(3)
P = {"x": (-1, 0), "y": (1, 0), "z": (0, H)}


def middle(a, b):
    return tuple((s + t) / 2 for s, t in zip(P[a], P[b]))


P |= {"xy": middle("x", "y"), "xz": middle("x", "z"), "yz": middle("y", "z"), "xyz": (0, H / 3)}
PLACE = {"x": "below left", "y": "below right", "z": "above", "xy": "below", "xz": "above left", "yz": "above right",
         "xyz": "right"}
ALT = ("Seven points: the corners x, y and z of a triangle, the middles xy, xz and yz of its sides, and the center xyz. The seven lines "
       "are the three sides, the three lines from a corner through the center to the middle of the opposite side, and the circle "
       "through the three middles. The side with x, xy and y is thick.")


@figure("a15-pgrp-basis", size=(WIDE, 2.5), alt=ALT)
def basis(c):
    for ln in LINES - {CIRCLE}:
        a, b = max(combinations(ln, 2), key=lambda t: math.dist(P[t[0]], P[t[1]]))
        thick = ln == {"x", "y", "xy"}
        c.segment(P[a], P[b], color="accent" if thick else "ink", width=2.2 if thick else 0.7)
    c.circle((0, H / 3), H / 3, color="ink", width=0.7)
    for k, p in P.items():
        c.point(p, k, pos=PLACE[k], r=2.8, gap=7 if k == "xyz" else 4.5)
