"""P4, Chapter 5, fig:ppp-map. The plan of the chapter.

Seven boxes, one for each of the Sections 5.2 to 5.8, with arrows from a result to a result that uses it. The program
checks that each of the sections is named once and that the boxes of a row do not overlap.
"""

from mhb.figlib import FULL, figure

BOXES = [
    ("point processes", 2, (1.9, 3.1), 3.4),
    ("Poisson processes", 3, (6.4, 3.1), 3.6),
    ("mapping, thinning", 4, (11.0, 3.1), 3.6),
    ("varying rates", 6, (15.2, 3.1), 2.8),
    ("tests on data", 8, (2.4, 0.7), 3.0),
    ("marks and sums", 5, (7.6, 0.7), 3.3),
    ("compound Poisson, ruin", 7, (13.0, 0.7), 4.4),
]
ARROWS = [(0, 1), (1, 2), (2, 3), (1, 4), (1, 5), (5, 6), (5, 2)]
H = 1.5
assert sorted(n for _, n, _, _ in BOXES) == list(range(2, 9))
for row in (BOXES[:4], BOXES[4:]):
    for (_, _, (xa, _), wa), (_, _, (xb, _), wb) in zip(row, row[1:]):
        assert xb - wb / 2 - (xa + wa / 2) >= 0.5

ALT = ("A diagram of seven boxes. A row of four boxes joined by arrows: point processes, Poisson processes, mapping "
       "and thinning, varying rates. From Poisson processes two arrows go down, to tests on data and to marks and "
       "sums. From marks and sums one arrow goes to compound Poisson processes and ruin, and one up to mapping and "
       "thinning.")


@figure("p4-ppp-map", size=(FULL, 1.5), alt=ALT)
def plan(c):
    c.view(-0.1, 16.8, -0.3, 4.1)
    for i, (words, sec, (x, y), w) in enumerate(BOXES):
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.25,
                       color="accent" if i == 1 else "ink", width=0.9 if i == 1 else 0.6)
        c.text((x, y + 0.25), words, size="footnotesize")
        c.text((x, y - 0.35), f"Section 5.{sec}", size="scriptsize", color="muted")
    for i, j in ARROWS:
        (x0, y0), (x1, y1) = BOXES[i][2], BOXES[j][2]
        if y0 == y1:
            c.arrow((x0 + BOXES[i][3] / 2, y0), (x1 - BOXES[j][3] / 2, y1), width=0.6)
        elif y0 < y1:
            c.arrow((x0 + (x1 - x0) * 0.3, y0 + H / 2), (x1 - 0.6, y1 - H / 2), width=0.6)
        else:
            c.arrow((x0 + (x1 - x0) * 0.25, y0 - H / 2), (x1, y1 + H / 2), width=0.6)
