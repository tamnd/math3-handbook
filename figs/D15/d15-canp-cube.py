"""D15, Chapter 11, fig:canp-cube. The routes on the cube {0, 1}^3 of the opening of the chapter.

The program builds the route from x to y for each of the 56 ordered pairs of different words: for i = 1, 2, 3 in
this order, flip bit i if x_i and y_i differ. It counts the routes on each of the 24 directed edges and checks that
each carries exactly 4 = 2^(d - 1) routes, as ex:canp-cube-loads says. It also checks that the routes through the
directed edge from 000 to 010 are exactly those from 000 or 100 to 010 or 011, and draws them on the right.
"""

import itertools
from collections import Counter

from mhb.figlib import FULL, figure, style

D = 3
WORDS = ["".join(w) for w in itertools.product("01", repeat=D)]


def route(x, y):
    out, cur = [x], x
    for i in range(D):
        if cur[i] != y[i]:
            cur = cur[:i] + y[i] + cur[i + 1:]
            out.append(cur)
    return out


ROUTES = {(x, y): route(x, y) for x in WORDS for y in WORDS if x != y}
assert len(ROUTES) == 56
LOAD = Counter((r[j], r[j + 1]) for r in ROUTES.values() for j in range(len(r) - 1))
assert len(LOAD) == 24 and set(LOAD.values()) == {4}
HOT = ("000", "010")
THROUGH = sorted(p for p, r in ROUTES.items() if any((r[j], r[j + 1]) == HOT for j in range(len(r) - 1)))
assert THROUGH == [("000", "010"), ("000", "011"), ("100", "010"), ("100", "011")]


def pos(w):
    b1, b2, b3 = (int(ch) for ch in w)
    return (1.7 * b2 + 0.8 * b1, 1.5 * b3 + 0.6 * b1)


ANG = {"000": 225, "010": 315, "001": 135, "011": 330, "100": 180, "110": 0, "101": 135, "111": 45}

ALT = ("Left: a cube drawn in perspective, with its eight vertices labelled by the words 000 to 111 of three bits. "
       "The first bit moves a vertex back and up, the second bit to the right, and the third bit up. The twelve "
       "edges are thin black lines, except the edge from 000 to 010 along the bottom front, which is a thick "
       "coloured arrow. Right: four lines of text, the four routes that use this arrow: 000 to 010; 000 to 010 to "
       "011; 100 to 000 to 010; and 100 to 000 to 010 to 011.")


@figure("d15-canp-cube", size=(0.9 * FULL, 2.6), alt=ALT)
def draw(c):
    for x in WORDS:
        for i in range(D):
            y = x[:i] + ("1" if x[i] == "0" else "0") + x[i + 1:]
            if x < y and (x, y) != HOT:
                c.segment(pos(x), pos(y), width=style.CTRL)
    c.arrow(pos(HOT[0]), pos(HOT[1]), color="accent", width=style.CURVE)
    for w in WORDS:
        c.point(pos(w), r=2.0)
        c.label(pos(w), w, pos=ANG[w], size="footnotesize", gap=4.0)
    x0, y0 = 4.6, 2.0
    for k, (x, y) in enumerate(THROUGH):
        text = r" \to ".join(ROUTES[(x, y)])
        c.label((x0, y0 - 0.55 * k), text, pos="right", size="footnotesize")
