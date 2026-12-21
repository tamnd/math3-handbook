"""P4, Chapter 1, fig:kext-map. The plan of the chapter.

Four boxes in a row: finite-dimensional laws (Section 1.2), consistency (Section 1.3), one law on the paths (Section
1.4) and the canonical process (Section 1.5), with arrows between them. Two boxes below the third one: what the law
cannot see (Section 1.6) and chains and sequences (Sections 1.7 and 1.8). The program checks that each of the
Sections 1.2 to 1.8 is named exactly once.
"""

from mhb.figlib import FULL, figure

BOXES = [
    ("finite-dimensional laws", "Section 1.2", (2.0, 3.0)),
    ("consistency", "Section 1.3", (6.2, 3.0)),
    ("one law on the paths", "Section 1.4", (10.4, 3.0)),
    ("canonical process", "Section 1.5", (14.6, 3.0)),
    ("what the law cannot see", "Section 1.6", (7.4, 0.6)),
    ("chains and sequences", "Sections 1.7 and 1.8", (13.4, 0.6)),
]
ARROWS = [(0, 1), (1, 2), (2, 3), (2, 4), (2, 5)]
W, H = 3.7, 1.5

named = []
for _, sec, _ in BOXES:
    named += [int(x[2]) for x in sec.replace("Sections ", "").replace("Section ", "").split(" and ")]
assert sorted(named) == [2, 3, 4, 5, 6, 7, 8]

ALT = ("A diagram of six boxes. A row of four boxes joined by arrows: finite-dimensional laws, consistency, one "
       "law on the paths, and the canonical process. From the third box two arrows go down to two boxes: what "
       "the law cannot see, and chains and sequences.")


@figure("p4-kext-map", size=(FULL, 1.5), alt=ALT)
def plan(c):
    c.view(-0.1, 16.7, -0.4, 4.0)
    for i, (words, sec, (x, y)) in enumerate(BOXES):
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.25,
                       color="accent" if i == 2 else "ink", width=0.9 if i == 2 else 0.6)
        c.text((x, y + 0.25), words, size="footnotesize")
        c.text((x, y - 0.35), sec, size="scriptsize", color="muted")
    for i, j in ARROWS:
        (x0, y0), (x1, y1) = BOXES[i][2], BOXES[j][2]
        if y0 == y1:
            c.arrow((x0 + W / 2, y0), (x1 - W / 2, y1), width=0.6)
        else:
            c.arrow((x0 + (x1 - x0) * 0.25, y0 - H / 2), (x1, y1 + H / 2), width=0.6)
