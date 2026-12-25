"""P4, Chapter 12, fig:ctm-map. The plan of the chapter.

Eight boxes, one for each of the Sections 12.1 to 12.8, with arrows. The program checks that each section is named
exactly once and that the boxes of one row do not touch.
"""

from mhb.figlib import FULL, figure

BOXES = [
    ("filtrations", "Section 12.2", (1.5, 3.0), 2.8),
    ("regular paths", "Section 12.3", (5.2, 3.0), 3.0),
    ("optional stopping", "Section 12.4", (9.2, 3.0), 3.4),
    ("strong Markov property", "Section 12.5", (14.0, 3.0), 4.4),
    ("ruin with drift", "Section 12.1", (1.6, 0.6), 3.0),
    ("Dynkin's formula", "Section 12.7", (5.9, 0.6), 3.4),
    ("harmonic functions", "Section 12.8", (10.2, 0.6), 3.6),
    ("reflection", "Section 12.6", (14.6, 0.6), 3.0),
]
# (from, to, x at the start, x at the end)
ARROWS = [(0, 1, 0, 0), (1, 2, 0, 0), (2, 4, 7.9, 2.6), (2, 5, 8.8, 6.4), (5, 6, 0, 0), (3, 6, 13.0, 11.2),
          (3, 7, 14.4, 14.6)]
H = 1.5

assert sorted(sec for _, sec, _, _ in BOXES) == [f"Section 12.{k}" for k in range(1, 9)]
for row in (BOXES[:4], BOXES[4:]):
    for (_, _, (xa, _), wa), (_, _, (xb, _), wb) in zip(row, row[1:]):
        assert xb - wb / 2 - (xa + wa / 2) >= 0.4

ALT = ("A diagram of eight boxes in two rows. The upper row is filtrations, regular paths, optional stopping and strong "
       "Markov property, and arrows join the first three. The lower row is ruin with drift, Dynkin's formula, harmonic "
       "functions and reflection. Arrows go from optional stopping down to ruin with drift and to Dynkin's formula, "
       "from Dynkin's formula to harmonic functions, and from strong Markov property down to harmonic functions and "
       "to reflection.")


@figure("p4-ctm-map", size=(FULL, 1.5), alt=ALT)
def plan(c):
    c.view(-0.1, 16.4, -0.4, 4.0)
    for i, (words, sec, (x, y), w) in enumerate(BOXES):
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.25,
                       color="accent" if i == 3 else "ink", width=0.9 if i == 3 else 0.6)
        c.text((x, y + 0.25), words, size="footnotesize")
        c.text((x, y - 0.35), sec, size="scriptsize", color="muted")
    for i, j, u, v in ARROWS:
        (x0, y0), (x1, y1) = BOXES[i][2], BOXES[j][2]
        if y0 == y1:
            c.arrow((x0 + BOXES[i][3] / 2, y0), (x1 - BOXES[j][3] / 2, y1), width=0.6)
        else:
            c.arrow((u, y0 - H / 2), (v, y1 + H / 2), width=0.6)
