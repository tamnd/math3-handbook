"""S20, Chapter 3, fig:gau-logs (05-gau-backwards.md).

A pile of logs seen from the end: circles of radius 0.5 that touch. Row r (r = 0..3 from the bottom) has 8 - r logs,
each row sits in the hollows of the row below, so it is shifted by 0.5 and raised by sqrt(3)/2. The numbers of the
rows are written on the right.
"""
import math

from mhb.figlib import FULL, figure

R = 0.5
rows = [8 - r for r in range(4)]
centres = [[(R + r * R + i, R + r * math.sqrt(3) / 2) for i in range(m)] for r, m in enumerate(rows)]
assert sum(rows) == 26 == 4 * (8 + 5) // 2
# each log above the bottom row touches two logs below it
for r in range(1, 4):
    for (x, y) in centres[r]:
        near = [q for q in centres[r - 1] if abs(math.dist((x, y), q) - 2 * R) < 1e-9]
        assert len(near) == 2


@figure("s20-gau-logs", size=(FULL * 0.7, 1.6), alt="A pile of logs seen from the end: 8 circles in the bottom row, then 7, 6 and 5 circles in the rows above, each row resting in the hollows of the row below. The numbers 8, 7, 6 and 5 stand to the right of the rows.")
def logs(c):
    for r, row in enumerate(centres):
        for p in row:
            c.circle(p, R, color="ink", width=0.7, fill=None)
            c.region([(p[0] + R * math.cos(t), p[1] + R * math.sin(t))
                      for t in [2 * math.pi * i / 48 for i in range(48)]], color="accent", k=0.85)
            c.circle(p, 0.45 * R, color="muted", width=0.4)
        x, y = row[-1]
        c.label((x + R, y), str(rows[r]), pos="right", size="small")
    c.segment((-0.2, 0), (8.2, 0), color="muted")
