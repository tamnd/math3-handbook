"""S18, Chapter 3, fig:rexp-product-squeeze (03-rexp-laws.md).

The law of the product for b = 2, x = y = sqrt 2, with one decimal. Row 1: 2^sqrt2 * 2^sqrt2 lies between
2^1.4 * 2^1.4 = 2^2.8 and 2^1.5 * 2^1.5 = 2^3. Row 2: 2^(2 sqrt 2) lies between 2^2.8 and 2^3, since
2.8 < 2 sqrt 2 < 3. Both rows show the same interval [2^2.8, 8] ~ [6.96, 8].
"""
import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
LO, HI = 2 ** 2.8, 2 ** 3.0
P1 = 2 ** R2 * 2 ** R2
P2 = 2 ** (2 * R2)
assert abs(2 ** 1.4 * 2 ** 1.4 - LO) < 1e-12 and abs(2 ** 1.5 * 2 ** 1.5 - HI) < 1e-12
assert 2.8 < 2 * R2 < 3.0 and LO < P1 < HI and LO < P2 < HI
assert 6.96 < LO < 6.97 and 7.10 < P2 < 7.11


@figure("s18-rexp-product-squeeze", size=(FULL, 1.6), aspect="auto", alt="A number line from 6.5 to 8.5 with two rows above it. Each row has the same interval from 2 to the 2.8, about 6.96, to 2 to the 3, which is 8. In the upper row a dot marks 2 to the root 2 times 2 to the root 2; in the lower row a dot marks 2 to the 2 root 2. Both dots are at about 7.10, inside the interval.")
def product_squeeze(c):
    c.number_line(6.5, 8.5, step=0.25, y=0, over=0.1, every=2)
    for y, lab in ((2, r"2^{\sqrt{2}} \cdot 2^{\sqrt{2}}"), (1, r"2^{2\sqrt{2}}")):
        c.segment((LO, y), (HI, y), color="ink", width=1.4)
        c.tick((LO, y), (0, 1), length=6)
        c.tick((HI, y), (0, 1), length=6)
        c.point((P2, y), color="accent")
        c.label((LO - 0.05, y), lab, pos="left", color="accent")
    c.label((LO, 2), r"2^{2.8}", pos="above", gap=4)
    c.label((HI, 2), r"2^{3}", pos="above", gap=4)
    for x in (LO, HI):
        c.segment((x, 0), (x, 2), color="muted", dash="dotted")
