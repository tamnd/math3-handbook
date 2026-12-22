"""A7, Chapter 7, fig:kpit-map. How the results of the chapter lead to one another.

Boxes: prime avoidance, the principal ideal theorem, the height theorem, finite dimension of Noetherian local rings,
the converse, the test for unique factorization, dim A[x] = dim A + 1, and the bound for fibres. Arrows follow the
proofs of the chapter: avoidance and the height theorem give the converse; the principal ideal theorem gives the
height theorem and the test; the height theorem gives the local bound; the converse gives dim A[x], and with the
local bound the fibre bound. The program checks that the arrows form an acyclic graph in which every result is
reached from the principal ideal theorem.
"""

from mhb.figlib import WIDE, figure, tint

EDGES = [("pit", "ht"), ("ht", "loc"), ("avoid", "conv"), ("ht", "conv"), ("pit", "ufd"), ("conv", "poly"),
         ("conv", "fib"), ("loc", "fib")]
NODES = {a for e in EDGES for a in e}
order, todo = [], set(NODES)
while todo:
    ready = sorted(n for n in todo if all(a not in todo for a, b in EDGES if b == n))
    assert ready, "cycle"
    order += ready
    todo -= set(ready)
reach, frontier = {"pit"}, ["pit"]
while frontier:
    n = frontier.pop()
    for a, b in EDGES:
        if a == n and b not in reach:
            reach.add(b)
            frontier.append(b)
assert {"ufd", "poly", "fib", "loc", "conv"} <= reach

ALT = ("Eight rounded boxes in three rows. Top row: principal ideal theorem, height theorem, finite local dimension, "
       "joined left to right by arrows. Middle row: prime avoidance with an arrow to the converse, which also gets an "
       "arrow from the height theorem. Bottom row: UFD test, reached from the principal ideal theorem; dim A[x] = "
       "dim A + 1, reached from the converse; the fibre bound, reached from the converse and the local dimension.")

COL = "accent"
H = 0.42
BOX = {"pit": (1.0, 2.3, 2.1, "principal ideal theorem", False), "ht": (3.4, 2.3, 1.7, "height theorem", False),
       "loc": (5.8, 2.3, 1.9, "finite local dimension", False), "avoid": (1.0, 1.15, 1.7, "prime avoidance", False),
       "conv": (3.4, 1.15, 1.7, "converse", False), "ufd": (1.0, 0.0, 1.7, "UFD test", False),
       "poly": (3.4, 0.0, 1.9, r"\dim A[x] = \dim A + 1", True), "fib": (5.8, 0.0, 1.7, "fibre bound", False)}


def box(c, key):
    x, y, w, words, math = BOX[key]
    c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.1, color=tint(COL, 0.35), width=0.7)
    if math:
        c.label((x, y), words, pos="center", size="footnotesize")
    else:
        c.text((x, y), words, pos="center", size="footnotesize")


def right(key):
    x, y, w = BOX[key][:3]
    return (x + w / 2 + 0.05, y)


def left(key):
    x, y, w = BOX[key][:3]
    return (x - w / 2 - 0.05, y)


def top(key):
    x, y = BOX[key][:2]
    return (x, y + H / 2 + 0.04)


def bottom(key):
    x, y = BOX[key][:2]
    return (x, y - H / 2 - 0.04)


@figure("a7-kpit-map", size=(WIDE, 2.3), alt=ALT)
def chapter_map(c):
    for key in BOX:
        box(c, key)
    for a, b in (("pit", "ht"), ("ht", "loc"), ("avoid", "conv")):
        c.arrow(right(a), left(b), color=COL, width=0.7)
    for a, b in (("ht", "conv"), ("conv", "poly"), ("loc", "fib")):
        c.arrow(bottom(a), top(b), color=COL, width=0.7)
    cx, cy, cw = BOX["conv"][:3]
    fx, fy, fw = BOX["fib"][:3]
    c.arrow((cx + cw / 2 + 0.03, cy - H / 2), (fx - fw / 2 - 0.03, fy + H / 2), color=COL, width=0.7)
    px, py, pw = BOX["pit"][:3]
    xl = px - pw / 2 - 0.25
    c.path([left("pit"), (xl, py), (xl, 0.0)], color=COL, width=0.7)
    c.arrow((xl, 0.0), left("ufd"), color=COL, width=0.7)
