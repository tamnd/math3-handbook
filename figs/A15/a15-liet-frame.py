"""A15, Chapter 9, fig:liet-frame. The frame of Sp_4(q) as an octagon of points and totally isotropic planes."""

from itertools import combinations
from math import cos, pi, sin

from mhb.figlib import WIDE, figure

# The vectors e_1, e_2, f_1, f_2 with their partner in a hyperbolic pair.
PARTNER = {"e_1": "f_1", "f_1": "e_1", "e_2": "f_2", "f_2": "e_2"}
CORNERS = [("e_1",), ("e_1", "e_2"), ("e_2",), ("e_2", "f_1"), ("f_1",), ("f_1", "f_2"), ("f_2",), ("f_2", "e_1")]
PLANES = {frozenset(p) for p in combinations(PARTNER, 2) if PARTNER[p[0]] != p[1]}
assert {frozenset(t) for t in CORNERS if len(t) == 2} == PLANES and len(PLANES) == 4
FLAGS = [(CORNERS[i], CORNERS[(i + 1) % 8]) for i in range(8)]
assert all(set(s) < set(t) or set(t) < set(s) for s, t in FLAGS)
SWAP = [{"e_1": "e_2", "e_2": "e_1", "f_1": "f_2", "f_2": "f_1"}, {"e_1": "e_1", "f_1": "f_1", "e_2": "f_2", "f_2": "e_2"}]


def image(w, t):
    return next(i for i, u in enumerate(CORNERS) if set(u) == {w[x] for x in t})


# The two generators are the reflections in the axes through the corners 1 and 0 of the marked edge.
assert all(image(SWAP[0], t) == (2 - i) % 8 and image(SWAP[1], t) == -i % 8 for i, t in enumerate(CORNERS))


def at(i, r):
    a = pi / 2 + pi / 8 - 2 * pi * i / 8
    return (r * cos(a), r * sin(a))


ALT = ("An octagon. Its corners are in turn full and empty. Clockwise from the top left they are <e_1>, <e_1, e_2>, <e_2>, <e_2, f_1>, <f_1>, <f_1, f_2>, <f_2>, <f_2, e_1>, "
       "the points full and the planes empty. The top edge from <e_1> to <e_1, e_2> is thick. Two dashed lines join its ends to the opposite corners.")


@figure("a15-liet-frame", size=(WIDE * 0.9, 2.9), alt=ALT)
def frame(c):
    for i in (0, 1):
        c.segment(at(i, 2.0), at(i + 4, 2.0), color="muted", width=0.9, dash="dashed")
    for i in range(8):
        c.segment(at(i, 2.0), at((i + 1) % 8, 2.0), color="accent" if i == 0 else "ink", width=2.6 if i == 0 else 1.0)
    for i, t in enumerate(CORNERS):
        c.point(at(i, 2.0), r=3.0, hollow=len(t) == 2)
        x, y = at(i, 2.0)
        name = r"\langle " + ", ".join(t) + r" \rangle"
        pos = "right" if x > 1 and abs(y) < 1 else "left" if x < -1 and abs(y) < 1 else ("above right" if x > 0 else "above left") if y > 0 else ("below right" if x > 0 else "below left")
        c.label((x, y), name, pos=pos, size="small", gap=6)
