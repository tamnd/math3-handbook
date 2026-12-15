"""D11, Chapter 2, fig:ivt-eight-puzzle. The two classes of the 8-puzzle, and the distances inside the solvable class.

Left: the 9! = 362880 arrangements of the board split into the 181440 that can reach the solved board and the
181440 that cannot. Right: the number of solvable positions that need exactly d moves, for d = 0 to 31. The method:
the program runs a breadth-first search from the solved board, as examples/D11/puzzle does, checks that it reaches
181440 positions, that the farthest need 31 moves and that there are two of them, and checks the parity test of
Section 5 on all 9! arrangements.
"""

import os
import sys
from collections import deque
from itertools import permutations

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import inversions  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

SOLVED = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def moves(s):
    b = s.index(0)
    r, c = divmod(b, 3)
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= r + dr < 3 and 0 <= c + dc < 3:
            t = list(s)
            j = 3 * (r + dr) + c + dc
            t[b], t[j] = t[j], t[b]
            yield tuple(t)


DIST = {SOLVED: 0}
queue = deque([SOLVED])
while queue:
    s = queue.popleft()
    for t in moves(s):
        if t not in DIST:
            DIST[t] = DIST[s] + 1
            queue.append(t)

COUNT = [0] * 32
for d in DIST.values():
    COUNT[d] += 1


def test(s):
    b = s.index(0)
    return (inversions([v or 9 for v in s]) + (2 - b // 3) + (2 - b % 3)) % 2 == 0


assert len(DIST) == 181440 and max(DIST.values()) == 31 and COUNT[31] == 2
assert COUNT[:6] == [1, 2, 4, 8, 16, 20] and max(COUNT) == COUNT[24] == 24047
assert all((p in DIST) == test(p) for p in permutations(range(9)))

ALT = ("Left: a tall bar cut into two equal halves, labelled 181440 positions that can reach the solved board and "
       "181440 that cannot. Right: a bar chart of the number of solvable positions against the number of moves they "
       "need, from 0 to 31. The bars grow to a peak of 24047 at 24 moves and fall to 2 at 31.")

H = 2.0
YMAX = 25000


@figure("d11-ivt-eight-puzzle", size=(FULL, 2.3), panels=2, share=False, ratios=(0.4, 1.0), aspect="auto", alt=ALT)
def eight(left, right):
    left.polygon([(0, 0), (0.6, 0), (0.6, H / 2), (0, H / 2)], color="ink", width=0.5, fill=tint("accent", 0.88))
    left.polygon([(0, H / 2), (0.6, H / 2), (0.6, H), (0, H)], color="ink", width=0.5, fill=tint("accent", 0.55))
    left.label((0.3, 1.5 * H / 2), r"181\,440", pos="center", size="footnotesize")
    left.label((0.3, H / 4), r"181\,440", pos="center", size="footnotesize")
    left.text((0.7, 1.5 * H / 2), "solvable", pos="right", size="footnotesize")
    left.text((0.7, H / 4), "not solvable", pos="right", size="footnotesize")
    w = 0.12
    for d, n in enumerate(COUNT):
        if n:
            right.polygon([(d * w, 0), ((d + 0.8) * w, 0), ((d + 0.8) * w, H * n / YMAX), (d * w, H * n / YMAX)],
                          color="accent", width=0.3, fill=tint("accent", 0.6))
    right.segment((0, 0), (32 * w, 0), color="ink", width=0.5)
    right.segment((0, 0), (0, H), color="ink", width=0.5)
    for d in (0, 10, 20, 31):
        right.tick(((d + 0.4) * w, 0), direction=(0, -1))
        right.label(((d + 0.4) * w, -0.05), str(d), pos="below", size="footnotesize", gap=1)
    for n in (10000, 20000):
        right.tick((0, H * n / YMAX), direction=(-1, 0))
        right.label((0, H * n / YMAX), rf"{n // 1000}\,000", pos="left", size="footnotesize", gap=2)
    right.text((16 * w, -0.45), "moves to the solved board", size="footnotesize")
    right.label(((24 + 0.4) * w, H * COUNT[24] / YMAX), r"24\,047", pos="above", size="scriptsize", gap=1)
