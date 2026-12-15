"""S20, Chapter 2, fig:ari-opening (index.md).

The first five rows of a theatre, seen from above: row 1 has 20 seats and each row has 2 seats more than the row
before. The rows are centred under the stage, so each row sticks out by one seat on each side of the row before.
"""
from mhb.figlib import FULL, figure

ROWS = 5
seats = [20 + 2 * (k - 1) for k in range(1, ROWS + 1)]
assert seats == [20, 22, 24, 26, 28]
assert 20 + 29 * 2 == 78                       # the question of the chapter: row 30
DY = 1.5


@figure("s20-ari-opening", size=(FULL, 2.0), alt="Seen from above, a stage and five rows of seats below it. Row 1 has 20 seats, row 2 has 22, row 3 has 24, row 4 has 26 and row 5 has 28. Each row is one seat wider on each side than the row before. Below the rows, dots and the question: row 30, how many seats?")
def opening(c):
    c.region([(-8, 0.6), (8, 0.6), (8, 2.0), (-8, 2.0)], color="muted", k=0.85, edge="muted")
    c.text((0, 1.3), "stage", size="small")
    for k, m in enumerate(seats, start=1):
        y = -DY * k
        xs = [i - (m - 1) / 2 for i in range(m)]
        assert abs(xs[0] + xs[-1]) < 1e-9
        for x in xs:
            c.point((x, y), color="accent", r=1.9)
        c.text((-15.2, y), f"row {k}", pos="left", size="small")
        c.label((15.2, y), str(m), pos="right", size="small")
    c.text((0, -DY * (ROWS + 1) + 0.2), "...", size="small")
    c.text((0, -DY * (ROWS + 2)), "row 30: how many seats?", size="small")
    c.text((16.3, -0.45), "seats", pos="center", size="small")
