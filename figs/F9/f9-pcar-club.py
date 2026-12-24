"""F9, Chapter 7, fig:pcar-club. Closed countable subsets of S that grow at the end, up to a point delta of S."""

from mhb.figlib import FULL, figure

DELTA, END = 6.4, 8.2
S = [0.3, 0.7, 1.2, 1.5, 2.1, 2.6, 2.9, 3.5, 4.0, 4.4, 4.9, 5.3, 5.6, 5.9, 6.1, DELTA, 6.9, 7.3, 7.8]
CONDITIONS = [[0.3, 1.2, 1.5], [2.1, 2.9], [4.0, 4.4], [5.3]]      # the new points of p_0, p_1, p_2, p_3
ROWS = [sum(CONDITIONS[:k + 1], []) for k in range(4)]
LIMIT = [*ROWS[-1], 5.9, 6.1]
assert all(x in S for x in LIMIT) and DELTA in S
assert all(max(ROWS[k]) < min(CONDITIONS[k + 1]) for k in range(3)) and max(LIMIT) < DELTA

ALT = ("The top line goes from 0 to omega_1, and small vertical marks show the points of S. Below it four rows p_0 to "
       "p_3 show sets of points under marks of S. Each row has all points of the row above it and new points to the "
       "right of them. The last row q has the points of p_3, more points that come close to a dashed vertical line, "
       "and a larger point on this line. The line is at a mark of S with the name delta.")


@figure("f9-pcar-club", size=(FULL * 0.92, 2.2), alt=ALT)
def club(c):
    dy = 0.5
    c.segment((0, 0), (END, 0), color="muted", width=0.6)
    c.label((0, 0), "S", pos="left", size="footnotesize", gap=8)
    c.label((END, 0), r"\omega_1", pos="right", size="footnotesize", gap=5)
    for x in S:
        c.tick((x, 0), length=7, width=0.9)
    c.segment((DELTA, 0), (DELTA, -dy * 6.1), color="muted", width=0.6, dash="dashed")
    c.label((DELTA, 0), r"\delta", pos="above", size="footnotesize", gap=6)
    for k, row in enumerate(ROWS):
        y = -dy * (k + 1)
        c.segment((0, y), (max(row), y), color="muted", width=0.5)
        c.label((0, y), "p_%d" % k, pos="left", size="footnotesize", gap=8)
        for x in row:
            c.point((x, y), r=2.0, color="accent" if x in CONDITIONS[k] else "ink")
    c.label((0, -dy * 5), r"\vdots", pos="left", size="footnotesize", gap=8)
    y = -dy * 6
    c.segment((0, y), (DELTA, y), color="muted", width=0.5)
    c.label((0, y), "q", pos="left", size="footnotesize", gap=8)
    for x in LIMIT:
        c.point((x, y), r=2.0)
    c.point((DELTA, y), r=2.8, color="accent")
