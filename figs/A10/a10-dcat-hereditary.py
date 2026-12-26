"""A10, Chapter 12, fig:dcat-hereditary. A complex of projective modules and the sum of its pieces with two terms."""

from mhb.figlib import FULL, figure

ALT = ("Left: four columns for the degrees 0 to 3. Each column has a lower block Z, and the columns 0, 1 and 2 also "
       "have an upper block L. From each L a colored arrow goes to a colored part of the block Z of the next column, "
       "the coboundaries. Right: the same blocks in four rows. Row 0 has the block Z of degree 0. For i from 1 to 3 "
       "row i has the block L of degree i minus 1 in the column i minus 1 and the block Z of degree i in the column "
       "i, with a colored arrow between them. The name of the row is H i.")
S, BW, BH = 1.55, 0.86, 0.62
OX = 7.6


def block(c, x, y, name, image):
    c.region([(x, y), (x + BW, y), (x + BW, y + BH), (x, y + BH)], color="muted", k=0.88, edge="muted", width=0.7)
    if image:
        c.region([(x, y), (x + 0.24, y), (x + 0.24, y + BH), (x, y + BH)], color="accent", k=0.6, edge="accent", width=0.7)
    c.label((x + BW / 2 + 0.1 * image, y + BH / 2), name, pos="center", size="small")


@figure("a10-dcat-hereditary", size=(FULL, 2.6), alt=ALT)
def hereditary(c):
    for i in range(4):
        x = i * S
        block(c, x, 0.2, f"Z^{i}", i > 0)
        if i < 3:
            block(c, x, 1.5, f"L^{i}", False)
            c.arrow((x + BW + 0.05, 1.75), (x + S + 0.1, 0.9), color="accent", width=1.1)
        c.label((x + BW / 2, -0.35), str(i), pos="center", size="small", color="muted")
        y = 2.4 - 0.95 * i
        block(c, OX + x, y, f"Z^{i}", i > 0)
        if i:
            block(c, OX + x - S, y, f"L^{i - 1}", False)
            c.arrow((OX + x - S + BW + 0.05, y + BH / 2), (OX + x - 0.04, y + BH / 2), color="accent", width=1.1)
        c.label((OX + x + BW + 0.1, y + BH / 2), f"H^{i}", pos="right", size="small")
        c.label((OX + x + BW / 2, -0.95), str(i), pos="center", size="small", color="muted")
    c.label((6.9, 1.2), r"=", pos="center")
