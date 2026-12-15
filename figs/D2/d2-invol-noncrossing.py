"""D2, Chapter 1, fig:invol-noncrossing. The fourteen noncrossing partitions of four points on a circle.

A partition of [4] is noncrossing when no a < b < c < d have a and c in one block and b and d in another. Drawn with
1, 2, 3, 4 clockwise on a circle, this says that the convex hulls of the blocks do not meet. The method: the program
lists the 15 partitions of [4] by restricted growth words, removes the one crossing partition {1, 3}, {2, 4}, sorts
the 14 others by their number of blocks (1, 6, 6 and 1 of them, the Narayana numbers), and writes under each the Dyck
path that the U^b D map of Section 1.6 gives, after checking that these 14 paths are all different.
"""

from itertools import combinations
import math

from mhb.figlib import FULL, figure, style, tint


def partitions(n):
    def rec(word, m):
        if len(word) == n:
            yield [[i + 1 for i in range(n) if word[i] == b] for b in range(m)]
            return
        for b in range(m + 1):
            yield from rec(word + [b], max(m, b + 1))
    yield from rec([], 0)


def crossing(p):
    return any(x < u < y < v for a in p for b in p if a is not b
               for x, y in combinations(a, 2) for u, v in combinations(b, 2))


def to_dyck(p, n):
    w = ""
    for i in range(1, n + 1):
        w += "".join("U" * len(bl) for bl in p if bl[0] == i) + "D"
    return w


ALL = list(partitions(4))
assert len(ALL) == 15
NC = sorted([p for p in ALL if not crossing(p)], key=lambda p: (len(p), to_dyck(p, 4)[::-1]))
assert len(NC) == 14 and [sum(len(p) == k for p in NC) for k in range(1, 5)] == [1, 6, 6, 1]
assert len({to_dyck(p, 4) for p in NC}) == 14

R, GX, GY = 0.28, 0.76, 1.0
ALT = ("Fourteen small circles in two rows of seven, each with four points numbered 1 to 4 clockwise from the top. "
       "In each circle the blocks of a partition are drawn: a block of three or four points as a shaded polygon, a "
       "block of two points as a segment, and a block of one point as a lone dot. No two blocks cross. Under each "
       "circle is a word of four letters U and four letters D.")


@figure("d2-invol-noncrossing", size=(FULL, 1.95), alt=ALT)
def noncrossing(c):
    for idx, p in enumerate(NC):
        cx, cy = (idx % 7) * GX, -(idx // 7) * GY
        P = {i: (cx + R * math.cos(math.radians(90 - 90 * (i - 1))), cy + R * math.sin(math.radians(90 - 90 * (i - 1))))
             for i in range(1, 5)}
        c.circle((cx, cy), R, color="light", width=style.CTRL)
        for bl in p:
            if len(bl) >= 3:
                c.polygon([P[i] for i in bl], fill=tint("accent", 0.75), color="accent", width=style.VECTOR)
            elif len(bl) == 2:
                c.segment(P[bl[0]], P[bl[1]], color="accent", width=style.CURVE)
        for i in range(1, 5):
            c.point(P[i], color="ink", r=1.6)
        c.text((cx, cy - R - 0.17), to_dyck(p, 4), pos="center", size="scriptsize")
