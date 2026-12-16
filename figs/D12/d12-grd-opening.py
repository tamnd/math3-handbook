"""D12, Chapter 7, fig:grd-opening. Twelve intervals and the six that the earliest finish time picks.

The program runs alg:grd-interval-scheduling on the twelve intervals below, checks by trying all subsets that no
seven of them are pairwise disjoint and that the chosen six are the only largest set, and draws the intervals as
bars on a time line, one row each, with the chosen ones in the accent colour.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

IV = {1: (0, 4), 2: (1, 3), 3: (2, 7), 4: (3, 5), 5: (4, 8), 6: (5, 7), 7: (6, 10), 8: (8, 11), 9: (9, 13),
      10: (11, 14), 11: (12, 17), 12: (14, 16)}


def schedule():
    chosen, last = [], float("-inf")
    for i in sorted(IV, key=lambda i: IV[i][1]):
        if IV[i][0] >= last:
            chosen.append(i)
            last = IV[i][1]
    return chosen


def disjoint(s):
    return all(IV[a][1] <= IV[b][0] or IV[b][1] <= IV[a][0] for a, b in combinations(s, 2))


CHOSEN = schedule()
assert CHOSEN == [2, 4, 6, 8, 10, 12]
assert not any(disjoint(s) for s in combinations(IV, 7))
assert [s for s in combinations(IV, 6) if disjoint(s)] == [tuple(CHOSEN)]

ALT = ("Twelve horizontal bars on a time line from 0 to 17, one per row, numbered 1 to 12 from the top. The bars "
       "2, 4, 6, 8, 10 and 12, from 1 to 3, 3 to 5, 5 to 7, 8 to 11, 11 to 14 and 14 to 16, are in the accent colour; "
       "the others are grey.")

H = 0.28


@figure("d12-grd-opening", size=(FULL, 2.3), alt=ALT, aspect="auto")
def opening(c):
    for t in range(0, 18):
        c.segment((t, 0.3), (t, -12 * H - 0.05), color="light", width=style.GRID)
    for t in range(0, 18, 2):
        c.label((t, -12 * H - 0.05), str(t), pos="below", size="footnotesize")
    for i, (s, f) in IV.items():
        y = -i * H
        on = i in CHOSEN
        c.polygon([(s, y - 0.09), (f, y - 0.09), (f, y + 0.09), (s, y + 0.09)],
                  fill=tint("accent", 0.35) if on else tint("muted", 0.8), color="accent" if on else "muted",
                  width=style.CTRL)
        c.label((-0.15, y), str(i), pos="left", size="footnotesize", color="ink" if on else "muted")
    c.text((17.4, -12 * H - 0.05), "time", pos="right", size="footnotesize")
