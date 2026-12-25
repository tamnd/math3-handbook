"""P4, Chapter 11, fig:bpth-map. The plan of the chapter.

Eight boxes, one for each of the Sections 11.1 to 11.8, with arrows. The program checks that each section is named
exactly once and that the boxes of one row do not touch.
"""

from mhb.figlib import FULL, figure

BOXES = [
    ("how rough is a path?", "Section 11.1", (1.9, 2.4), 4.2),
    ("Lévy's modulus", "Section 11.3", (7.2, 4.6), 3.6),
    ("iterated logarithm", "Section 11.4", (12.0, 4.6), 3.6),
    ("0-1 law at time 0", "Section 11.2", (7.2, 2.4), 3.6),
    ("zero set", "Section 11.7", (12.0, 2.4), 3.6),
    ("variation, integrals", "Section 11.8", (7.2, 0.2), 3.8),
    ("monotone pieces, maxima", "Section 11.5", (12.1, 0.2), 5.0),
    ("points of increase", "Section 11.6", (17.1, 0.2), 3.8),
]
ARROWS = [(0, 1), (0, 3), (0, 5), (1, 2), (2, 4), (3, 4), (3, 6), (6, 7)]
H = 1.5

assert sorted(sec for _, sec, _, _ in BOXES) == [f"Section 11.{k}" for k in range(1, 9)]
for _, _, (xa, ya), wa in BOXES:
    for _, _, (xb, yb), wb in BOXES:
        assert ya != yb or xa >= xb or xb - wb / 2 - (xa + wa / 2) >= 0.4

ALT = ("A diagram of eight boxes. Arrows go from the box how rough is a path to Lévy's modulus, to the 0-1 law at time 0 "
       "and to variation and integrals. An arrow goes from Lévy's modulus to the iterated logarithm. The iterated "
       "logarithm and the 0-1 law both point to the zero set. The 0-1 law also points to monotone pieces and maxima, and "
       "from there an arrow goes to points of increase.")


@figure("p4-bpth-map", size=(FULL, 1.9), alt=ALT)
def plan(c):
    c.view(-0.3, 19.1, -0.7, 5.5)
    for i, (words, sec, (x, y), w) in enumerate(BOXES):
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.25,
                       color="accent" if i == 3 else "ink", width=0.9 if i == 3 else 0.6)
        c.text((x, y + 0.25), words, size="footnotesize")
        c.text((x, y - 0.35), sec, size="scriptsize", color="muted")
    for i, j in ARROWS:
        (x0, y0), (x1, y1) = BOXES[i][2], BOXES[j][2]
        if x0 == x1:
            c.arrow((x0, y0 - H / 2), (x1, y1 + H / 2), width=0.6)
        else:
            up = (y1 > y0) - (y1 < y0)
            c.arrow((x0 + BOXES[i][3] / 2, y0 + 0.35 * up), (x1 - BOXES[j][3] / 2, y1 - 0.35 * up), width=0.6)
