"""D5, Chapter 12, fig:expc-opening. The Tanner graph of the [7, 4] Hamming code.

Position i is joined to check j when digit j of the number i in base two is 1.
"""

from mhb.figlib import FULL, figure

EDGES = [(i, j) for i in range(1, 8) for j in range(3) if i >> j & 1]
assert len(EDGES) == 12 and all(sum(j == k for _, j in EDGES) == 4 for k in range(3))
assert [sum(i == k for i, _ in EDGES) for k in range(1, 8)] == [1, 1, 2, 1, 2, 2, 3]

ALT = ("Seven dots on the left with the numbers 1 to 7, and three squares on the right with the names check 1, check 2 "
       "and check 3. Check 1 is joined to 1, 3, 5, 7, check 2 to 2, 3, 6, 7, and check 3 to 4, 5, 6, 7.")


@figure("d5-expc-opening", size=(0.7 * FULL, 2.3), alt=ALT)
def draw(c):
    def left(i):
        return (0, 4 - i)

    def right(j):
        return (6, 2 - 2 * j)

    for i, j in EDGES:
        c.segment(left(i), right(j), color="ink", width=0.7)
    for i in range(1, 8):
        c.point(left(i), r=3)
        c.label(left(i), str(i), pos="left", gap=6)
    for j in range(3):
        x, y = right(j)
        c.polygon([(x - 0.17, y - 0.17), (x + 0.17, y - 0.17), (x + 0.17, y + 0.17), (x - 0.17, y + 0.17)],
                  fill="white", color="accent", width=1.2)
        c.text((x + 0.17, y), f"check {j + 1}", pos="right", gap=4)
    c.text((0, 4.0), "positions", pos="center", size="footnotesize", color="muted")
