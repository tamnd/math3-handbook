"""P4, Chapter 9, fig:gpr-map. The plan of the chapter.

Seven boxes, one for each of the Sections 9.2 to 9.8, with arrows from a result to a result that uses it. The program
checks that each of the sections is named once and that the boxes of a row do not overlap.
"""

from mhb.figlib import FULL, figure

TOP, LOW = 3.1, 0.7
BOXES = [
    ("Ornstein-Uhlenbeck", 4, (1.9, TOP), 3.7),
    ("stationary", 3, (5.5, TOP), 2.3),
    ("covariance", 2, (8.6, TOP), 2.4),
    ("bridge, fractional", 5, (12.0, TOP), 3.3),
    ("series", 6, (15.4, TOP), 2.0),
    ("regression", 7, (8.6, LOW), 2.4),
    ("kernels in C5", 8, (12.0, LOW), 2.8),
]
ARROWS = [(2, 1), (1, 0), (2, 3), (3, 4), (2, 5), (1, 5), (5, 6)]
H = 1.5
assert sorted(n for _, n, _, _ in BOXES) == list(range(2, 9))
for row in (BOXES[:5], BOXES[5:]):
    for (_, _, (xa, _), wa), (_, _, (xb, _), wb) in zip(row, row[1:]):
        assert xb - wb / 2 - (xa + wa / 2) >= 0.5

ALT = ("A diagram of seven boxes. In the middle of the top row is the box covariance. Arrows go from it to the left, to "
       "stationary and on to Ornstein-Uhlenbeck, and to the right, to bridge and fractional and on to series. Below it "
       "is the box regression, with arrows from covariance and from stationary, and one more arrow on to kernels in C5.")


@figure("p4-gpr-map", size=(FULL, 1.5), alt=ALT)
def plan(c):
    c.view(-0.1, 16.6, -0.3, 4.1)
    for i, (words, sec, (x, y), w) in enumerate(BOXES):
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.25,
                       color="accent" if i == 2 else "ink", width=0.9 if i == 2 else 0.6)
        c.text((x, y + 0.25), words, size="footnotesize")
        c.text((x, y - 0.35), f"Section 9.{sec}", size="scriptsize", color="muted")
    for i, j in ARROWS:
        (x0, y0), (x1, y1) = BOXES[i][2], BOXES[j][2]
        if y0 == y1:
            s = 1 if x1 > x0 else -1
            c.arrow((x0 + s * BOXES[i][3] / 2, y0), (x1 - s * BOXES[j][3] / 2, y1), width=0.6)
        elif x0 == x1:
            c.arrow((x0, y0 - H / 2), (x1, y1 + H / 2), width=0.6)
        else:
            c.arrow((x0 + 0.5, y0 - H / 2), (x1 - 0.8, y1 + H / 2), width=0.6)
