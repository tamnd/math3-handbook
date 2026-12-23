"""G13, Chapter 10, fig:smo-regular. Regular and smooth for four schemes.

The program checks the facts behind the table for p = 3, 5, 7: the common zeros of an equation and its derivatives over F_p, and
the binomials that make (x - s)^p equal to x^p - s^p.
"""

import math

from mhb.figlib import FULL, figure, tint

for p in (3, 5, 7):
    F = range(p)
    line = [x for x in F if (x ** 3 - x) % p == 0 and (3 * x * x - 1) % p == 0]       # singular points of y^2 = x^3 - x, y = 0
    cusp = [x for x in F if x ** 3 % p == 0 and 3 * x * x % p == 0]
    assert line == [] and cusp == [0]
    assert all(math.comb(p, i) % p == 0 for i in range(1, p))
ROWS = [(r"y^2 = x^3 - x", r"\mathbb{F}_p", True, True, r"\text{smooth}"),
        (r"y^2 = x^3", r"\mathbb{F}_p", False, False, r"\text{singular at } (0, 0)"),
        (r"x^p = t", r"\mathbb{F}_p(t)", True, False, r"(x - s)^p = 0,\ \text{not reduced}"),
        (r"y^2 = x^p - t", r"\mathbb{F}_p(t)", True, False, r"y^2 = (x - s)^p,\ \text{singular}")]
assert all(regular for _, _, regular, smooth, _ in ROWS if smooth)                     # smooth implies regular
XS, H = [0.0, 2.55, 4.45, 6.1, 9.35], 0.72
ALT = ("A table with four rows. Over F_p, y squared = x cubed minus x is regular and smooth, and it stays smooth over the algebraic "
       "closure. Over F_p, y squared = x cubed is not regular and not smooth, and it is singular at the origin. Over F_p(t), "
       "x to the p = t is regular and not smooth, and it becomes not reduced. Over F_p(t), y squared = x to the p minus t is "
       "regular and not smooth, and it becomes singular.")


@figure("g13-smo-regular", size=(FULL, 1.9), alt=ALT)
def regular(c):
    for x, name in zip(XS, ("scheme", "over", "regular", "smooth", "over the closure"), strict=True):
        c.text((x, 0), name, size="footnotesize")
    c.segment((-1.3, -0.5 * H), (11.7, -0.5 * H), color="ink", width=0.6)
    for i, (eq, base, reg, smo, after) in enumerate(ROWS, 1):
        y = -i * H
        c.label((XS[0], y), eq, pos="center", size="footnotesize")
        c.label((XS[1], y), base, pos="center", size="footnotesize")
        for x, yes in ((XS[2], reg), (XS[3], smo)):
            c.path([(x - 0.55, y - 0.25), (x + 0.55, y - 0.25), (x + 0.55, y + 0.25), (x - 0.55, y + 0.25)], color="muted",
                   width=0.5, closed=True, fill=tint("accent", 0.7) if yes else "white", layer=0)
            c.text((x, y), "yes" if yes else "no", size="footnotesize")
        c.label((XS[4], y), after, pos="center", size="footnotesize")
        if i < 4:
            c.segment((-1.3, y - 0.5 * H), (11.7, y - 0.5 * H), color="light", width=0.5, layer=0)
