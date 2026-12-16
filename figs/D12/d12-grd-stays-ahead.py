"""D12, Chapter 7, fig:grd-stays-ahead. The greedy and an optimal schedule, with the greedy finish times ahead.

Eight intervals a to h. The earliest finish time picks a, c, e, g; the set b, d, f, h is another largest set. The
program checks both sets, checks that no five intervals are pairwise disjoint, and checks f(i_r) <= f(j_r) for each
r, which is the claim of thm:grd-interval-scheduling. The two schedules are drawn in two rows, with dotted lines
that join the r-th finish times.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

IV = {"a": (0, 2), "b": (1, 3), "c": (2, 5), "d": (3, 6), "e": (5, 8), "f": (6, 9), "g": (8, 10), "h": (9, 11)}


def disjoint(s):
    return all(IV[x][1] <= IV[y][0] or IV[y][1] <= IV[x][0] for x, y in combinations(s, 2))


GREEDY, last = [], -1
for x in sorted(IV, key=lambda x: IV[x][1]):
    if IV[x][0] >= last:
        GREEDY.append(x)
        last = IV[x][1]
OTHER = ["b", "d", "f", "h"]
assert GREEDY == ["a", "c", "e", "g"] and disjoint(OTHER)
assert not any(disjoint(s) for s in combinations(IV, 5))
assert all(IV[g][1] <= IV[o][1] for g, o in zip(GREEDY, OTHER))

ALT = ("Two rows of bars on a time line from 0 to 11. The upper row, labelled greedy, has a from 0 to 2, c from 2 to "
       "5, e from 5 to 8 and g from 8 to 10. The lower row, labelled optimal, has b from 1 to 3, d from 3 to 6, f from "
       "6 to 9 and h from 9 to 11. Dotted lines join the right ends of a and b, c and d, e and f, g and h; each greedy "
       "end is one unit to the left.")


@figure("d12-grd-stays-ahead", size=(FULL, 1.2), alt=ALT, aspect="auto")
def ahead(c):
    rows = ((GREEDY, 0.6, "accent", "greedy"), (OTHER, 0.0, "ink", "optimal"))
    for t in range(0, 12):
        c.label((t, -0.3), str(t), pos="below", size="footnotesize")
        c.segment((t, -0.3), (t, 0.85), color="light", width=style.GRID)
    for g, o in zip(GREEDY, OTHER):
        c.segment((IV[g][1], 0.6), (IV[o][1], 0.0), color="ink", width=style.CTRL, dash="dashed")
    for names, y, col, word in rows:
        for x in names:
            s, f = IV[x]
            c.polygon([(s, y - 0.12), (f, y - 0.12), (f, y + 0.12), (s, y + 0.12)], fill=tint(col, 0.75),
                      color=col, width=style.CTRL)
            c.label(((s + f) / 2, y), x, pos="center", size="footnotesize")
        c.text((-0.2, y), word, pos="left", size="footnotesize", color=col)
