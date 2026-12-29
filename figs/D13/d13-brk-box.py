"""D13, Chapter 5, fig:brk-box. The ten partitions that fit in the box with 2 rows and 3 columns, ordered by
inclusion of their diagrams. Each partition (l1, l2) is drawn as its diagram in a small box, at the place
(0.6 (l1 - l2), 0.45 (l1 + l2)). Checked: there are ten partitions, the lines are exactly the covers (one more
cell), and the six partitions with a thick frame are exactly those that cover exactly one partition, the rectangles
(j, ..., j)."""

from mhb.figlib import figure

A, B = 2, 3
PARTS = [(l1, l2) for l1 in range(B + 1) for l2 in range(l1 + 1) if l2 <= B]
assert len(PARTS) == 10


def leq(u, v):
    return u[0] <= v[0] and u[1] <= v[1]


COVERS = [(u, v) for u in PARTS for v in PARTS if leq(u, v) and sum(v) == sum(u) + 1]
IRR = sorted(v for v in PARTS if sum(1 for u, w in COVERS if w == v) == 1)
assert IRR == [(1, 0), (1, 1), (2, 0), (2, 2), (3, 0), (3, 3)]
assert all(v[1] in (0, v[0]) for v in IRR)

DX, DY = 0.6, 0.45
CELL = 0.11
HW, HH = B * CELL / 2, A * CELL / 2


def at(v):
    return (DX * (v[0] - v[1]), DY * (v[0] + v[1]))


def clip(p, q, gap=0.05):
    """The part of the segment from p to q outside the two small boxes around p and q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = min((HW + gap) / abs(dx), (HH + gap) / abs(dy))
    return (p[0] + t * dx, p[1] + t * dy), (q[0] - t * dx, q[1] - t * dy)


ALT = ("Ten small boxes of two rows and three columns, each with the diagram of a partition filled in from the upper "
       "left corner, joined by lines in a Hasse diagram. From the bottom: the empty box; one cell; two cells in a "
       "row and two cells in a column; three in a row and the partition 2, 1; then 3, 1 and 2, 2; then 3, 2; and the "
       "full box at the top. The boxes of the partitions 1; 2; 1, 1; 3; 2, 2 and 3, 3 have thick coloured frames.")


@figure("d13-brk-box", size=(3.0, 3.1), aspect="equal", alt=ALT)
def draw(c):
    for u, v in COVERS:
        p, q = clip(at(u), at(v))
        c.segment(p, q, width=0.6, color="muted")
    for v in PARTS:
        x, y = at(v)
        x0, y1 = x - HW, y + HH
        for row in range(A):
            for col in range(v[row]):
                c.region([(x0 + col * CELL, y1 - row * CELL), (x0 + (col + 1) * CELL, y1 - row * CELL),
                          (x0 + (col + 1) * CELL, y1 - (row + 1) * CELL), (x0 + col * CELL, y1 - (row + 1) * CELL)],
                         color="accent", k=0.45)
        for row in range(1, A):
            c.segment((x0, y1 - row * CELL), (x0 + B * CELL, y1 - row * CELL), width=0.3, color="light")
        for col in range(1, B):
            c.segment((x0 + col * CELL, y1), (x0 + col * CELL, y1 - A * CELL), width=0.3, color="light")
        mark = v in IRR
        c.polygon([(x - HW, y - HH), (x + HW, y - HH), (x + HW, y + HH), (x - HW, y + HH)],
                  color="accent" if mark else "ink", width=1.1 if mark else 0.5)
