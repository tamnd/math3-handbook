"""D5, Chapter 12, fig:expc-ldpc. A (3, 6)-regular Tanner graph with 24 positions and 12 checks.

The list is the graph Regular(24, 3, 6) with seed 1 that TestSmall of examples/D5/expander prints. Position k has the
checks LEFT[k]. The picture shows the edges of one position and of one check dark.
"""

from mhb.figlib import FULL, figure

LEFT = [[5, 7, 3], [10, 7, 6], [7, 1, 3], [9, 6, 8], [11, 1, 8], [0, 5, 3], [8, 5, 0], [8, 2, 11], [9, 4, 5], [0, 9, 5],
        [2, 11, 7], [6, 0, 4], [10, 0, 11], [7, 4, 1], [1, 10, 3], [6, 4, 0], [2, 11, 3], [9, 10, 6], [2, 8, 1],
        [3, 9, 10], [4, 6, 8], [5, 2, 4], [1, 11, 10], [2, 9, 7]]
assert len(LEFT) == 24 and all(len(set(a)) == 3 for a in LEFT)
assert all(sum(j in a for a in LEFT) == 6 for j in range(12))
POS, CHECK = 3, 1
assert CHECK not in LEFT[POS]

ALT = ("A row of 24 dots above a row of 12 squares. Each dot is joined to 3 squares and each square to 6 dots. The three "
       "edges of one dot and the six edges of one square are dark, and the other edges are light.")


@figure("d5-expc-ldpc", size=(FULL, 1.7), alt=ALT)
def draw(c):
    def top(i):
        return (i, 5.2)

    def low(j):
        return (2 * j + 0.5, 0)

    for i, a in enumerate(LEFT):
        for j in a:
            if i != POS and j != CHECK:
                c.segment(top(i), low(j), color="light", width=0.5)
    for i, a in enumerate(LEFT):
        for j in a:
            if i == POS or j == CHECK:
                c.segment(top(i), low(j), color="accent" if i == POS else "ink", width=1.1)
    for i in range(24):
        c.point(top(i), r=2.4, color="accent" if i == POS else "ink")
    for j in range(12):
        x, y = low(j)
        s = 0.2
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)],
                  fill="ink" if j == CHECK else "white", color="ink", width=0.9)
