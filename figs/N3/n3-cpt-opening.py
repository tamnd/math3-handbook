"""N3, Chapter 4, fig:cpt-opening.

An open cover of [0, 1] and a finite subcover. Each point x of [0, 1] gets the open interval of radius
r(x) = 0.06 + 0.08 x about it, so the family of these intervals covers [0, 1]. The figure draws a sample of the
cover in grey and a finite subcover in the accent colour, each interval at its own height above the line.

The method: the subcover is chosen greedily from the left. Start with the interval about 0; while the right end b
of the last chosen interval is at most 1, take the interval about the point b, which contains b. The program checks
that the chosen open intervals cover [0, 1].
"""

from mhb.figlib import FULL, figure


def r(x):
    return 0.06 + 0.08 * x


SUB = [0.0]
while SUB[-1] + r(SUB[-1]) <= 1:
    b = SUB[-1] + r(SUB[-1])
    SUB.append(b)
for x0, x1 in zip(SUB, SUB[1:]):
    assert x1 - r(x1) < x0 + r(x0)  # consecutive intervals overlap
assert SUB[0] - r(SUB[0]) < 0 and SUB[-1] + r(SUB[-1]) > 1
SAMPLE = [i / 13 for i in range(14)]
ALT = ("A number line from 0 to 1. Above it, many short open intervals are drawn as grey bars at different "
       "heights, each centred at a point of the line and wider towards the right. A few of them, drawn as "
       "coloured bars, overlap one another and together reach from left of 0 to right of 1. They form a finite "
       "subcover.")


@figure("n3-cpt-opening", size=(FULL, 1.6), alt=ALT)
def opening(c):
    c.view(-0.12, 1.36, -0.17, 0.32)
    c.number_line(0, 1, step=0.25, over=0.06, arrows="")
    c.point((0, 0), color="ink", r=1.5)
    c.point((1, 0), color="ink", r=1.5)
    for i, x in enumerate(SAMPLE):
        y = 0.05 + 0.025 * (i % 4)
        c.segment((max(x - r(x), -0.1), y), (x + r(x), y), color="muted", width=0.9)
    for i, x in enumerate(SUB):
        y = 0.17 + 0.05 * (i % 3)
        c.segment((x - r(x), y), (x + r(x), y), color="accent", width=1.6)
        c.point((x, y), color="accent", r=1.1)
    c.label((1.27, 0.22), "subcover", pos="center", size="footnotesize", math=False, color="accent")
    c.label((1.27, 0.09), "cover", pos="center", size="footnotesize", math=False, color="muted")
