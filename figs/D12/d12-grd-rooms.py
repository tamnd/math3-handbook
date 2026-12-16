"""D12, Chapter 7, fig:grd-rooms. Interval partitioning, the depth and the rooms as rows.

The twelve intervals of fig:grd-opening. The program runs alg:grd-interval-partitioning (by start time, with a
heap of rooms keyed by the time they become free), checks that each room holds pairwise disjoint intervals, that it
opens 4 rooms, and that the depth is 4, reached at the time 6.5 by the intervals 3, 5, 6 and 7. Each room is a row.
"""

import heapq
from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

IV = {1: (0, 4), 2: (1, 3), 3: (2, 7), 4: (3, 5), 5: (4, 8), 6: (5, 7), 7: (6, 10), 8: (8, 11), 9: (9, 13),
      10: (11, 14), 11: (12, 17), 12: (14, 16)}

ROOM, heap = {}, []
for i in sorted(IV, key=lambda i: IV[i][0]):
    s, f = IV[i]
    if heap and heap[0][0] <= s:
        _, r = heapq.heappop(heap)
    else:
        r = max(ROOM.values(), default=-1) + 1
    ROOM[i] = r
    heapq.heappush(heap, (f, r))
K = max(ROOM.values()) + 1
for r in range(K):
    mine = [i for i in IV if ROOM[i] == r]
    assert all(IV[a][1] <= IV[b][0] or IV[b][1] <= IV[a][0] for a, b in combinations(mine, 2))
DEPTH = max(sum(1 for s, f in IV.values() if s <= t + 0.5 < f) for t in range(18))
assert K == DEPTH == 4
assert [i for i in IV if IV[i][0] <= 6.5 < IV[i][1]] == [3, 5, 6, 7]
assert ROOM == {1: 0, 2: 1, 3: 2, 4: 1, 5: 0, 6: 1, 7: 3, 8: 1, 9: 2, 10: 0, 11: 3, 12: 1}

ALT = ("Four rows labelled room 1 to room 4 on a time line from 0 to 17. Room 1 holds the intervals 1, 5 and 10, "
       "room 2 holds 2, 4, 6, 8 and 12, room 3 holds 3 and 9, and room 4 holds 7 and 11. A dashed vertical line at "
       "time 6.5 crosses the intervals 3, 5, 6 and 7, one in each room.")

H = 0.42


@figure("d12-grd-rooms", size=(FULL, 1.6), alt=ALT, aspect="auto")
def rooms(c):
    for t in range(0, 18, 2):
        c.label((t, -K * H + 0.1), str(t), pos="below", size="footnotesize")
    c.segment((6.5, 0.25), (6.5, -K * H + 0.12), color="accent", width=style.CTRL, dash="dashed")
    for r in range(K):
        y = -r * H
        c.text((-0.2, y), f"room {r + 1}", pos="left", size="footnotesize")
        c.segment((0, y), (17, y), color="light", width=style.GRID)
    for i, (s, f) in IV.items():
        y = -ROOM[i] * H
        c.polygon([(s + 0.04, y - 0.13), (f - 0.04, y - 0.13), (f - 0.04, y + 0.13), (s + 0.04, y + 0.13)],
                  fill=tint("accent", 0.75), color="accent", width=style.CTRL)
        c.label(((s + f) / 2, y), str(i), pos="center", size="footnotesize")
