"""A10, Chapter 9, fig:dbcx-two-filtrations. The filtrations of a total complex by columns and by rows.

The program checks that D = d_I + d_II maps each of the two shaded parts into itself.
"""

from mhb.figlib import FULL, figure

N = 4
PLACES = [(p, q) for p in range(N) for q in range(N)]
FIRST = {x for x in PLACES if x[0] >= 2}
SECOND = {x for x in PLACES if x[1] >= 1}
for part in (FIRST, SECOND):
    for p, q in part:
        for t in ((p + 1, q), (p, q + 1)):
            assert t in part or t not in PLACES

ALT = ("Two grids of dots with four columns and four rows, crossed by gray diagonals. On the left the columns 2 and 3 "
       "are shaded and have the label I F^2. On the right the rows 1, 2 and 3 are shaded and have the label II F^1.")
STEP = 6.0


@figure("a10-dbcx-two-filtrations", size=(FULL, 2.6), alt=ALT)
def two(c):
    m = 0.4
    for k, (x0, y0, name, pos) in enumerate(((2, 0, r"{}^{I}F^2", (2.5, 3.75)), (0, 1, r"{}^{II}F^1", (1.5, 3.75)))):
        s = k * STEP
        c.region([(s + x0 - m, y0 - m), (s + 3 + m, y0 - m), (s + 3 + m, 3 + m), (s + x0 - m, 3 + m)], color="accent",
                 k=0.84, edge="accent", width=0.8)
        for n in range(2 * N - 1):
            a, b = max(0, n - N + 1), min(n, N - 1)
            e = 0.22
            c.segment((s + a - e, n - a + e), (s + b + e, n - b - e), color="muted", width=0.5)
        for p, q in PLACES:
            c.point((s + p, q), r=1.6)
        c.label((s + pos[0], pos[1]), name, pos="center", color="accent")
        for i in range(N):
            c.label((s + i, -0.55), str(i), pos="below", size="scriptsize", color="muted")
            c.label((s - 0.55, i), str(i), pos="left", size="scriptsize", color="muted")
        c.label((s + 3.85, -0.55), "p", pos="below", size="small")
        c.label((s - 0.55, 3.75), "q", pos="left", size="small")
