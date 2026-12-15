"""D11, Chapter 4, fig:xtr-matching. Two matchings with no crossing of five red and five blue points.

The points are those of examples/D11/uncross, divided by 10; no three of them lie on a line. The method: the program
runs the uncrossing process from the matching that pairs red i with blue 4 - i, always swapping the first crossing
pair, as the Go program does. It takes 5 swaps, the total length falls 16.98, 16.50, 15.33, 14.66, 9.68, 8.03, and
the last matching has no crossing. Then the program tries all 120 matchings: the least total length is 6.51, at a
different matching, which has no crossing either.
"""

import math
from itertools import combinations, permutations

from mhb.figlib import FULL, figure

RED = [(0.0, 0.0), (1.0, 2.0), (2.5, 0.6), (3.6, 2.4), (4.6, 0.2)]
BLUE = [(0.5, 1.6), (1.8, 0.1), (2.2, 2.5), (3.4, 0.9), (4.8, 1.9)]


def side(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def cross(p, q, r, s):
    return side(p, q, r) * side(p, q, s) < 0 and side(r, s, p) * side(r, s, q) < 0


def length(m):
    return sum(math.dist(RED[i], BLUE[m[i]]) for i in range(5))


def crossings(m):
    return sum(cross(RED[i], BLUE[m[i]], RED[j], BLUE[m[j]]) for i, j in combinations(range(5), 2))


assert all(side(a, b, c) != 0 for a, b, c in combinations(RED + BLUE, 3))
m = [4, 3, 2, 1, 0]
RUN = [tuple(m)]
while True:
    for i, j in combinations(range(5), 2):
        if cross(RED[i], BLUE[m[i]], RED[j], BLUE[m[j]]):
            m[i], m[j] = m[j], m[i]
            RUN.append(tuple(m))
            break
    else:
        break
assert [round(length(t), 2) for t in RUN] == [16.98, 16.5, 15.33, 14.66, 9.68, 8.03]
END = RUN[-1]
LEAST = min(permutations(range(5)), key=length)
assert END == (1, 2, 0, 4, 3) and crossings(END) == 0
assert LEAST == (1, 0, 3, 2, 4) and crossings(LEAST) == 0 and round(length(LEAST), 2) == 6.51
assert sorted(length(p) for p in permutations(range(5)))[1] > length(LEAST)

ALT = ("Two panels with the same five red points, drawn filled, and five blue points, drawn hollow. Left, the "
       "matching where the uncrossing process stops, total length 8.03: no two segments cross. Right, the matching "
       "of least total length, 6.51, with shorter segments, none crossing.")


def draw(c, mt, total):
    for i, j in enumerate(mt):
        c.segment(RED[i], BLUE[j], color="accent", width=1.2)
    for p in RED:
        c.point(p, r=2.4)
    for p in BLUE:
        c.point(p, r=2.4, hollow=True)
    c.text((2.4, -0.5), f"total {total:.2f}", size="footnotesize")


@figure("d11-xtr-matching", size=(FULL, 1.9), panels=2, alt=ALT)
def matching(left, right):
    draw(left, END, length(END))
    draw(right, LEAST, length(LEAST))
