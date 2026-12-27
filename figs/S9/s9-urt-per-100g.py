"""S9, Chapter 3, fig:urt-per-100g. Two jars of honey: 250 g for 30 and 400 g for 44, drawn as bars to one scale and
cut into pieces of 100 g. Each 100 g of the first jar costs 12 (and its last 50 g cost 6), and each 100 g of the
second costs 11."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib import tint

JARS = [("jar A", 250, 30), ("jar B", 400, 44)]
U = 0.011        # canvas cm for 1 g


@figure("s9-urt-per-100g", size=(FULL, 1.3), alt="Two bars of 250 g and 400 g cut into pieces of 100 g. The pieces of jar A are labelled 12, 12 and 6, because the last piece is 50 g; the four pieces of jar B are labelled 11.")
def per100(c):
    for r, (name, g, price) in enumerate(JARS):
        y = -r * 1.0
        per = Fraction(price * 100, g)
        assert per.denominator == 1
        c.polygon([(0, y), (g * U, y), (g * U, y + 0.55), (0, y + 0.55)], color="ink", width=0.8,
                  fill=tint("accent", 0.85 if r else 0.7))
        for k in range(0, g, 100):
            c.path([(k * U, y), (k * U, y + 0.55)], color="ink", width=0.5)
            w = min(100, g - k)
            part = per * w / 100
            assert part.denominator == 1
            c.label(((k + w / 2) * U, y + 0.275), str(part), pos="center", size="small")
        c.text((-0.2, y + 0.275), name, pos="left", size="small")
        c.label((g * U + 0.15, y + 0.275), f"{g}\\ \\text{{g for}}\\ {price}", pos="right", size="small")
