"""P1, Chapter 2, fig:cp-total-probability. A partition B_1, ..., B_4 of the sample space and an event A cut by it.

The sample space is a rectangle, cut by vertical lines into four strips B_1 to B_4. The event A is an ellipse that
meets each strip; the four pieces A ∩ B_i are shaded in the accent colour. The program checks that the ellipse meets
each strip and that the areas of the four pieces add up to the area of the ellipse.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style, tint

W, H = 6.0, 3.0
CUTS = [0.0, 1.2, 2.9, 4.3, 6.0]
CX, CY, RX, RY = 3.0, 1.45, 2.4, 0.95
assert CX - RX < CUTS[1] and CX + RX > CUTS[3]


def piece(x0, x1, n=60):
    """The part of the ellipse between x = x0 and x = x1, as a polygon."""
    x0, x1 = max(x0, CX - RX), min(x1, CX + RX)
    xs = np.linspace(x0, x1, n)
    h = RY * np.sqrt(np.clip(1 - ((xs - CX) / RX) ** 2, 0, None))
    return list(zip(xs, CY + h)) + list(zip(xs[::-1], (CY - h)[::-1]))


def area(poly):
    p = np.array(poly)
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], 1)) - np.dot(p[:, 1], np.roll(p[:, 0], 1)))


total = sum(area(piece(CUTS[i], CUTS[i + 1], 2000)) for i in range(4))
assert abs(total - math.pi * RX * RY) < 1e-3

ALT = ("A rectangle, the sample space, cut by three vertical lines into four strips labelled B 1 to B 4. An ellipse A "
       "lies across all four strips, and its four pieces, A intersect B i, are shaded.")


@figure("p1-total-probability", size=(WIDE, 2.2), alt=ALT)
def total_probability(c):
    for i in range(4):
        c.region(piece(CUTS[i], CUTS[i + 1]), k=0.75 if i % 2 == 0 else 0.6)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=style.VECTOR)
    for x in CUTS[1:-1]:
        c.segment((x, 0), (x, H), color="ink", width=style.VECTOR)
    for i in range(4):
        c.label(((CUTS[i] + CUTS[i + 1]) / 2, H - 0.3), rf"B_{i + 1}", pos="center")
        if i in (1, 2):
            c.label(((CUTS[i] + CUTS[i + 1]) / 2, CY), rf"A \cap B_{i + 1}", pos="center", size="footnotesize")
    c.label((CX - RX + 0.15, CY + 0.75), "A", pos="above left", color="accent")
    c.curve([(CX + RX * math.cos(t), CY + RY * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)],
            color="accent", width=style.VECTOR)
    c.label((W, 0), r"\Omega", pos="below left")
