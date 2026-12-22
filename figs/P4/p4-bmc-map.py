"""P4, Chapter 10, fig:bmc-map. The plan of the chapter.

Eight boxes, one for each of the Sections 10.1 to 10.8, with arrows. The program checks that each section is named
exactly once and that the boxes of one row do not touch.
"""

from mhb.figlib import FULL, figure

BOXES = [
    ("finite grids", "Section 10.1", (1.25, 3.0), 2.5),
    ("modifications", "Section 10.2", (4.35, 3.0), 2.7),
    ("Kolmogorov-Chentsov", "Section 10.3", (8.1, 3.0), 3.8),
    ("Brownian motion", "Section 10.4", (12.0, 3.0), 3.0),
    ("sharp exponent", "Section 10.5", (15.35, 3.0), 2.7),
    ("fields, other processes", "Section 10.8", (5.0, 0.6), 4.2),
    ("Wiener's series", "Section 10.6", (9.6, 0.6), 3.0),
    ("several dimensions, paths", "Section 10.7", (14.2, 0.6), 4.7),
]
ARROWS = [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (6, 3), (3, 7)]
H = 1.5

assert sorted(sec for _, sec, _, _ in BOXES) == [f"Section 10.{k}" for k in range(1, 9)]
for row in (BOXES[:5], BOXES[5:]):
    for (_, _, (xa, _), wa), (_, _, (xb, _), wb) in zip(row, row[1:]):
        assert xb - wb / 2 - (xa + wa / 2) >= 0.4

ALT = ("A diagram of eight boxes. A row of five boxes joined by arrows: finite grids, modifications, "
       "Kolmogorov-Chentsov, Brownian motion and sharp exponent. Below it are three boxes. An arrow goes from "
       "Kolmogorov-Chentsov down to fields and other processes, one from Wiener's series up to Brownian motion, and "
       "one from Brownian motion down to several dimensions and paths.")


@figure("p4-bmc-map", size=(FULL, 1.5), alt=ALT)
def plan(c):
    c.view(-0.1, 16.8, -0.4, 4.0)
    for i, (words, sec, (x, y), w) in enumerate(BOXES):
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.25,
                       color="accent" if i == 2 else "ink", width=0.9 if i == 2 else 0.6)
        c.text((x, y + 0.25), words, size="footnotesize")
        c.text((x, y - 0.35), sec, size="scriptsize", color="muted")
    for i, j in ARROWS:
        (x0, y0), (x1, y1) = BOXES[i][2], BOXES[j][2]
        if y0 == y1:
            c.arrow((x0 + BOXES[i][3] / 2, y0), (x1 - BOXES[j][3] / 2, y1), width=0.6)
        else:
            s = 1 if y1 > y0 else -1
            c.arrow((x0 + (x1 - x0) * 0.25, y0 + s * H / 2), (x1 - (x1 - x0) * 0.25, y1 - s * H / 2), width=0.6)
