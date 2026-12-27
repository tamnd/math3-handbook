"""F8, Chapter 12, fig:stbl-opening. The relation a < b on the numbers 1 to 5 as a table and as a graph.

The program computes each entry of the table from the numbers. It checks that the edges of the graph are the ones
of the table, that there are 10 of them, and that the ones of each row start one place later than in the row above.
"""

from mhb.figlib import FULL, figure, tint

N = 5
ONE = {(a, b) for a in range(1, N + 1) for b in range(1, N + 1) if a < b}
assert len(ONE) == 10
for a in range(1, N):
    assert min(b for (r, b) in ONE if r == a) == a + 1
assert not any(r == N for (r, b) in ONE)

ALT = ("On the left a table with the rows and the columns 1 to 5. The entry is 1 if the row number is less than the "
       "column number, and these entries form a staircase in the upper right half. On the right a graph with five "
       "points in an upper row and five points in a lower row, and an edge from a to b if a is less than b.")


@figure("f8-stbl-opening", size=(FULL * 0.9, 2.1), alt=ALT)
def opening(c):
    s = 0.9
    for a in range(1, N + 1):
        c.label((-0.55, -(a - 0.5) * s), "%d" % a, pos="center", size="small", color="muted")
        c.label(((a - 0.5) * s, 0.4), "%d" % a, pos="center", size="small", color="muted")
        for b in range(1, N + 1):
            x, y = (b - 1) * s, -(a - 1) * s
            on = (a, b) in ONE
            c.polygon([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], fill=tint("accent", 0.72) if on else None,
                      color="muted", width=0.5)
            c.label((x + s / 2, y - s / 2), "1" if on else "0", pos="center", size="small",
                    color="ink" if on else "muted")
    c.label((-0.55, 0.42), "a", pos="center", size="small", color="ink")
    c.label((N * s + 0.35, 0.4), "b", pos="center", size="small", color="ink")
    x0, d, top, low = 7.0, 1.15, -0.55, -3.75
    for (a, b) in sorted(ONE):
        c.segment((x0 + a * d, top), (x0 + b * d, low), color="accent", width=0.9)
    for a in range(1, N + 1):
        c.point((x0 + a * d, top), r=2.4)
        c.point((x0 + a * d, low), r=2.4)
        c.label((x0 + a * d, top + 0.45), "%d" % a, pos="center", size="small")
        c.label((x0 + a * d, low - 0.45), "%d" % a, pos="center", size="small")
    c.label((x0 + 0.3, top), "a", pos="center", size="small")
    c.label((x0 + 0.3, low), "b", pos="center", size="small")
