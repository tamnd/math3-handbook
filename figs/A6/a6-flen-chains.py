"""A6, Chapter 9, fig:flen-chains. A descending chain in Z and an ascending chain in Z(2^infinity).

Left: row k holds the multiples of 2^k in [-8, 8], for k = 0, 1, 2, 3, with the label 2^k Z. Right: the circle
of radius 0.35 + 0.3k holds the 2^k points j/2^k of H_k, at the angle 2 pi j/2^k. The new points of each H_k are in
the accent colour. The program checks the counts of the points.
"""

import math

from mhb.figlib import FULL, figure

ROWS = [[n for n in range(-8, 9) if n % 2 ** k == 0] for k in range(4)]
assert [len(r) for r in ROWS] == [17, 9, 5, 3]
H = [[j / 2 ** k for j in range(2 ** k)] for k in range(4)]
assert [len(h) for h in H] == [1, 2, 4, 8]
assert all(set(H[k]) <= set(H[k + 1]) for k in range(3))

ALT = ("Left: four rows of dots. Row 1 shows the integers from minus 8 to 8, row 2 the even ones, row 3 the "
       "multiples of 4, row 4 the multiples of 8, with the labels Z, 2Z, 4Z, 8Z. Right: four circles around one "
       "centre with 1, 2, 4 and 8 dots, the points of H 0 to H 3 in Z of 2 to the infinity. The new dots of each "
       "circle are in the accent colour.")

SX, DY, X0 = 0.17, 0.42, 5.2
NAMES = [r"\mathbb{Z}", r"2\mathbb{Z}", r"4\mathbb{Z}", r"8\mathbb{Z}"]


@figure("a6-flen-chains", size=(FULL, 2.2), alt=ALT)
def chains(c):
    for k, row in enumerate(ROWS):
        y = -DY * k
        c.path([(-8 * SX - 0.1, y), (8 * SX + 0.1, y)], color="muted", width=0.4)
        c.label((-8 * SX - 0.2, y), NAMES[k], pos="left", size="footnotesize")
        for n in row:
            c.point((SX * n, y), r=1.3)
    c.label((0, -DY * 4 + 0.05), r"\vdots", pos="center", size="footnotesize")
    for k, h in enumerate(H):
        r = 0.35 + 0.3 * k
        ring = [(X0 + r * math.cos(2 * math.pi * i / 96), -0.65 + r * math.sin(2 * math.pi * i / 96)) for i in range(96)]
        c.path(ring, color="muted", width=0.4, closed=True)
        for t in h:
            new = k == 0 or t not in H[k - 1]
            a = 2 * math.pi * t + math.pi / 2
            c.point((X0 + r * math.cos(a), -0.65 + r * math.sin(a)), r=1.4, color="accent" if new else "ink")
        c.label((X0 + 1.35, 0.55 - 0.33 * k), rf"|H_{k}| = {2 ** k}", pos="right", size="footnotesize")
