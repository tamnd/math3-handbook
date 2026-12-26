"""C9, Chapter 4, fig:hmsg-merkle-damgard. Two messages of the same length whose chains first meet at one box.

A diagram with no computed data. The upper chain hashes x = (x_1, x_2, x_3) and the lower chain x' = (x'_1, x'_2,
x'_3), each from IV, with the length block L last. The chains are different up to the third box and equal from its
output on, so the inputs of the third boxes are a collision of h.
"""

from mhb.figlib import figure, style, tint

ALT = ("Two chains of boxes labelled h, one above the other, both starting at IV. Blocks x1, x2, x3 enter the upper "
       "boxes from above and blocks x'1, x'2, x'3 enter the lower boxes from below. The chain values are z1, z2 "
       "above and z'1, z'2 below. The third boxes of both chains are coloured: their outputs are the same value "
       "z3 = z'3, and from there one common chain takes the length block L and gives H(x) = H(x').")

W, HT = 0.9, 0.6
XS = (1.5, 3.3, 5.1)
TOP, BOT, MID = 2.0, 0.0, 1.0


def box(c, x, y, hot=False):
    c.rounded_rect(x - W / 2, y - HT / 2, x + W / 2, y + HT / 2, 0.08, color="accent" if hot else "ink",
                   fill=tint("accent", 0.85) if hot else None)
    c.label((x, y), "h", pos="center")


@figure("c9-hmsg-merkle-damgard", size=(5.3, 2.4), aspect="equal", alt=ALT)
def chain(c):
    for y, prime, side in ((TOP, "", 1), (BOT, "'", -1)):
        c.label((0.0, y), r"\mathrm{IV}", pos="center", size="footnotesize")
        c.arrow((0.3, y), (XS[0] - W / 2, y))
        for i, x in enumerate(XS):
            box(c, x, y, hot=(i == 2))
            c.arrow((x, y + side * 0.85), (x, y + side * HT / 2))
            c.label((x, y + side * 0.85), f"x{prime}_{i + 1}", pos="above" if side > 0 else "below",
                    size="footnotesize")
        for i in range(2):
            c.arrow((XS[i] + W / 2, y), (XS[i + 1] - W / 2, y))
            c.label(((XS[i] + XS[i + 1]) / 2, y), f"z{prime}_{i + 1}", pos="above" if side > 0 else "below",
                    size="footnotesize")
        c.path([(XS[2] + W / 2, y), (6.4, y), (6.7, MID)], color="accent", width=style.VECTOR)
    c.label((6.7, MID), "z_3 = z'_3", pos="left", size="footnotesize", color="accent", gap=6)
    c.arrow((6.7, MID), (7.9 - W / 2, MID))
    box(c, 7.9, MID)
    c.arrow((7.9, MID + 0.85), (7.9, MID + HT / 2))
    c.label((7.9, MID + 0.85), "L", pos="above", size="footnotesize")
    c.arrow((7.9 + W / 2, MID), (9.0, MID))
    c.label((9.0, MID), "H(x) = H(x')", pos="right", size="footnotesize")
