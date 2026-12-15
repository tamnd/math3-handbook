"""D1, Chapter 3, fig:reflection. The reflection principle for the line y = x + 1.

A lattice path from A = (0, 0) to B = (7, 5) touches the line L: y = x + 1 first at P = (1, 2). The part of the path
from A to P is drawn solid, its mirror image from A' = (-1, 1) to P dashed, and the rest of the path is shared. The
method: the program walks the word of the path, finds its first point on L, reflects the part before it by
(x, y) -> (y - 1, x + 1), checks that the result is a lattice path from A' to B, and checks by brute force over all
words that the paths from A to B that touch L are as many as the paths from A' to B, binom(12, 4) = 495.
"""

from itertools import combinations
from math import comb

from mhb.figlib import FULL, figure, tint

T = 1
WORD = "ENN" + "EENENEENE"
A, B = (0, 0), (7, 5)


def walk(start, word):
    pts = [start]
    for s in word:
        x, y = pts[-1]
        pts.append((x + 1, y) if s == "E" else (x, y + 1))
    return pts


def sigma(p):
    return (p[1] - T, p[0] + T)


PTS = walk(A, WORD)
assert PTS[-1] == B
J = next(i for i, (x, y) in enumerate(PTS) if y == x + T)
assert PTS[J] == (1, 2)
MIRROR = [sigma(p) for p in PTS[:J + 1]]
assert MIRROR[0] == (-1, 1) and MIRROR[-1] == PTS[J]
assert all(abs(q[0] - p[0]) + abs(q[1] - p[1]) == 1 and q[0] >= p[0] and q[1] >= p[1]
           for p, q in zip(MIRROR, MIRROR[1:]))


def touching(m, n):
    count = 0
    for places in combinations(range(m + n), n):
        word = ["E"] * (m + n)
        for i in places:
            word[i] = "N"
        if any(y == x + T for x, y in walk((0, 0), word)):
            count += 1
    return count


assert touching(7, 5) == comb(12, 4) == 495     # paths from (-1, 1) to (7, 5): 8 steps E, 4 steps N

ALT = ("A grid from x = -1 to 7 and y = 0 to 5 with the diagonal line L: y = x + 1. A solid path starts at A = (0, 0), "
       "goes right, then up twice to the point P = (1, 2) on L, and then continues right and up to B = (7, 5). A "
       "dashed path, the mirror image of the first part, goes from A' = (-1, 1) up and right to P.")

U = 0.4


def s(p):
    return (p[0] * U, p[1] * U)


@figure("d1-reflection", size=(FULL * 0.8, 2.5), alt=ALT)
def reflection(c):
    for x in range(-1, 8):
        c.segment(s((x, 0)), s((x, 5)), color="light", width=0.4)
    for y in range(0, 6):
        c.segment(s((-1, y)), s((7, y)), color="light", width=0.4)
    c.segment(s((-1, 0)), s((4.4, 5.4)), color="muted", width=0.6)
    c.label(s((4.4, 5.4)), r"L\colon y = x + 1", pos="right", size="footnotesize", color="muted")
    c.path([s(p) for p in PTS[:J + 1]], color="accent", width=1.6)
    c.path([s(p) for p in PTS[J:]], color="ink", width=1.6)
    c.path([s(p) for p in MIRROR], color="accent", width=1.6, dash="dashed")
    for p, name, pos in ((A, "A", "below"), (B, "B", "right"), (PTS[J], "P", "above left"),
                         (MIRROR[0], "A'", "left")):
        c.point(s(p), r=2.0, color="ink")
        c.label(s(p), name, pos=pos, size="footnotesize")
