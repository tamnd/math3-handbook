"""F1, Chapter 10, fig:hilbert-hotel. Hilbert's hotel: the moves n -> n + 1 and n -> 2n.

Each panel is a row of rooms 1, 2, ..., 9 with an arc from room n to the room of the move. (a) The move n -> n + 1
frees room 1. (b) The move n -> 2n frees the odd rooms, which are drawn in the accent. The method: the program
computes the moves, checks that each is injective on the rooms shown and that the free rooms are exactly room 1 and the
odd rooms, and draws an arc only when both ends are in the picture.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

ROOMS = list(range(1, 10))
W = 0.62          # the width of a room
MOVES = [lambda n: n + 1, lambda n: 2 * n]

for mv, free in zip(MOVES, [{1}, {1, 3, 5, 7, 9}]):
    targets = [mv(n) for n in ROOMS]
    assert len(set(targets)) == len(targets)                     # no two guests share a room
    big = range(1, 200)                                          # on a long stretch of rooms
    assert {m for m in ROOMS} - {mv(n) for n in big} == free     # the free rooms of the picture

ALT = ("Two rows of nine hotel rooms numbered 1 to 9. In the top row arcs go from each room to the next one, and "
       "room 1 is left empty. In the bottom row arcs go from room 1 to 2, 2 to 4, 3 to 6 and 4 to 8, and the odd "
       "rooms 1, 3, 5, 7, 9 are shaded as free.")


def room_x(n):
    return (n - 1) * W


def arc(c, a, b, h, color="ink"):
    p = np.array([room_x(a), 0.3])
    q = np.array([room_x(b), 0.3])
    mid = (p + q) / 2 + np.array([0.0, h])
    ts = np.linspace(0.0, 1.0, 40)
    pts = [(1 - t) ** 2 * p + 2 * (1 - t) * t * mid + t * t * q for t in ts]
    c.path(pts, color=color, width=style.VECTOR, arrow="->")


def rooms(c, free):
    for n in ROOMS:
        x = room_x(n)
        box = [(x - 0.25, -0.25), (x + 0.25, -0.25), (x + 0.25, 0.25), (x - 0.25, 0.25)]
        if n in free:
            c.region(box, k=0.75)
        c.polygon(box, color="ink", width=style.CONSTR)
        c.label((x, -0.25), str(n), pos="below")
    c.label((room_x(ROOMS[-1]) + 0.55, 0.0), r"\cdots", pos="center")


@figure("f1-hilbert-hotel", size=(FULL, 2.6), panels=2, cols=1, alt=ALT)
def hotel(top, bottom):
    rooms(top, {1})
    for n in ROOMS[:-1]:
        arc(top, n, n + 1, 0.35)
    top.text((room_x(1) - 0.3, 0.0), "new guest", pos="left", color="accent")
    top.caption = r"one new guest: $n$ moves to $n + 1$"
    rooms(bottom, {1, 3, 5, 7, 9})
    for n in ROOMS:
        if 2 * n in ROOMS:
            arc(bottom, n, 2 * n, 0.3 + 0.18 * n)
    bottom.caption = r"a bus of new guests: $n$ moves to $2n$"
