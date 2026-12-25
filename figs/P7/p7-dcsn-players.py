"""P7, Chapter 2, fig:dcsn-players. Batting averages of 18 players in 1970: after 45 times at bat, shrunken toward the
common mean, and for the rest of the season. The data are Table 1 of Efron and Morris (1975). The program computes the
shrunken values and checks the common mean, the factor, the two total errors and the count 16 of 18.
"""

from mhb.figlib import WIDE, figure

HITS = [18, 17, 16, 15, 14, 14, 13, 12, 11, 11, 10, 10, 10, 10, 10, 9, 8, 7]
REST = [.346, .298, .276, .222, .273, .270, .263, .210, .269, .230, .264, .256, .303, .264, .226, .285, .316, .200]
Y = [h / 45 for h in HITS]
MEAN = sum(Y) / 18
V = MEAN * (1 - MEAN) / 45
FACTOR = 1 - 15 * V / sum((y - MEAN) ** 2 for y in Y)
Z = [MEAN + FACTOR * (y - MEAN) for y in Y]
WORSE = [i for i in range(18) if abs(Z[i] - REST[i]) > abs(Y[i] - REST[i])]
assert abs(MEAN - 0.265) < 5e-4 and abs(FACTOR - 0.212) < 1e-3
assert abs(sum((y - p) ** 2 for y, p in zip(Y, REST)) - 0.075) < 1e-3
assert abs(sum((z - p) ** 2 for z, p in zip(Z, REST)) - 0.021) < 1e-3
assert WORSE == [9, 14]

ALT = ("Three horizontal rows of points over the numbers 0.15 to 0.4. In the top row the points spread from 0.156 to "
       "0.4. In the middle row they are close together around 0.265. In the bottom row they spread from 0.2 to 0.346. "
       "Lines join the three points of each player. Two of the 18 broken lines are dashed.")


@figure("p7-dcsn-players", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def players(c):
    for x in (0.15, 0.2, 0.25, 0.3, 0.35, 0.4):
        c.tick((x, -0.25), direction=(0, 1))
        c.label((x, -0.25), f"{x:g}", pos="below", size="footnotesize")
    c.segment((0.145, -0.25), (0.41, -0.25), color="ink", width=0.5)
    c.segment((MEAN, -0.25), (MEAN, 2.2), color="muted", width=0.8, dash="dotted")
    for i in range(18):
        bad = i in WORSE
        c.polyline([(Y[i], 2), (Z[i], 1), (REST[i], 0)], color="ink" if bad else "accent",
                   width=1.1 if bad else 0.6, dash="dashed" if bad else "solid")
    for row, values in ((2, Y), (1, Z), (0, REST)):
        for v in values:
            c.point((v, row), color="ink", r=1.3)
    c.label((0.405, 1.93), "45 times at bat", pos="below right", math=False, size="footnotesize")
    c.label((0.405, 1.0), "shrunken", pos="right", math=False, size="footnotesize")
    c.label((0.405, 0.0), "rest of the season", pos="right", math=False, size="footnotesize")
