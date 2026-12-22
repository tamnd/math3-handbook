"""A7, Chapter 6, fig:nlst-maximal. Points of the plane and the maximal ideals of k[x, y].

Four points of the plane are matched with their ideals (x - a, y - b). The program checks for each pair that both
generators vanish at the point, and that at each of the other points one of them does not.
"""

from mhb.figlib import WIDE, figure, tint

PTS = [((1.0, 1.9), (1, 2), "(x - 1, y - 2)"), ((-1.1, 1.0), (-1, 1), "(x + 1, y - 1)"), ((0.0, 0.0), (0, 0), "(x, y)"),
       ((1.9, -1.0), (2, -1), "(x - 2, y + 1)")]
GENS = [(a, b) for _, (a, b), _ in PTS]   # the generators x - a and y - b
for i, (a, b) in enumerate(GENS):
    for j, (_, (p, q), _) in enumerate(PTS):
        assert ((p - a, q - b) == (0, 0)) == (i == j)

ALT = ("On the left a plane with axes x and y and four points, (1, 2), (-1, 1), (0, 0) and (2, -1). On the right a "
       "column of four boxes with the ideals (x - 1, y - 2), (x + 1, y - 1), (x, y) and (x - 2, y + 1). A two-way "
       "arrow joins each point to the box of its ideal.")

COL = "accent"
BX = 5.4


@figure("a7-nlst-maximal", size=(WIDE, 2.2), alt=ALT)
def maximal(c):
    c.polygon([(-2.0, -1.8), (2.6, -1.8), (2.6, 2.6), (-2.0, 2.6)], fill=tint(COL, 0.88), color=None)
    c.arrow((-2.0, 0), (2.6, 0), color="muted", width=0.5)
    c.arrow((0, -1.8), (0, 2.6), color="muted", width=0.5)
    c.label((2.6, 0), "x", pos="above left", size="footnotesize")
    c.label((0, 2.6), "y", pos="below left", size="footnotesize")
    for (_, (a, b), name), y in zip(PTS, (2.2, 1.0, -0.35, -1.45)):
        c.rounded_rect(BX - 1.25, y - 0.36, BX + 1.25, y + 0.36, 0.12, color=tint(COL, 0.5), width=0.7)
        c.label((BX, y), name, pos="center", size="footnotesize")
        d = (BX - 1.25 - a, y - b)
        c.arrow((a + 0.05 * d[0], b + 0.05 * d[1]), (BX - 1.32, y), color="muted", width=0.5, both=True)
        c.point((a, b), f"({a}, {b})", pos="below left" if (a, b) == (0, 0) else "above left", color=COL,
                size="footnotesize", r=2.0)
