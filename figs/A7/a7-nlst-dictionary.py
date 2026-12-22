"""A7, Chapter 6, fig:nlst-dictionary. Four radical ideals of k[x, y] and their varieties, with inclusions reversed.

The ideals (0), (y - x^2), (x, y) and (1) grow from bottom to top. The varieties are the plane, the parabola, the
origin and the empty set. The program checks the inclusions of the ideals: y - x^2 = 1 y - x x lies in (x, y). It checks
the drawn points of the parabola against the equation, and that the origin lies on the parabola.
"""

from mhb.figlib import WIDE, figure, tint

for x in range(-3, 4):
    for y in range(-3, 4):
        assert y - x * x == (-x) * x + 1 * y   # y - x^2 lies in (x, y)
PAR = [(-0.68 + 1.36 * k / 40, (-0.68 + 1.36 * k / 40) ** 2) for k in range(41)]
assert all(abs(y - x * x) < 1e-12 for x, y in PAR) and (0 - 0 * 0) == 0

ALT = ("Four rows, joined from left to right by two-way arrows. From bottom to top the left column holds the ideals "
       "(0), (y - x^2), (x, y) and (1), with inclusion signs between them that open upward. The right column shows the "
       "whole plane as a shaded rectangle, a parabola, a point at the crossing of the axes, and the sign of the empty "
       "set, with inclusion signs that open downward.")

COL = "accent"
NAMES = ["(0)", r"(y - x^2)", "(x, y)", "(1)"]
KIND = ["prime", "prime", "maximal", ""]
W, H = 0.85, 0.36   # half the sides of a picture
STEP = 1.15
PX = 4.2


@figure("a7-nlst-dictionary", size=(WIDE * 0.85, 3.2), alt=ALT)
def dictionary(c):
    for i, name in enumerate(NAMES):
        y = i * STEP
        c.label((0, y), name, pos="center", size="footnotesize")
        if KIND[i]:
            c.text((-0.75, y), KIND[i], pos="left", size="scriptsize", color="muted")
        c.arrow((0.8, y), (PX - W - 0.25, y), color="muted", width=0.5, both=True)
        if i < 3:
            c.label((0, y + STEP / 2), r"\cup", pos="center", size="footnotesize")
            c.label((PX, y + STEP / 2), r"\cap", pos="center", size="footnotesize")
        box = [(PX - W, y - H), (PX + W, y - H), (PX + W, y + H), (PX - W, y + H)]
        if i == 3:
            c.label((PX, y), r"\emptyset", pos="center", size="footnotesize")
            continue
        c.polygon(box, fill=tint(COL, 0.85) if i == 0 else None, color="muted", width=0.4)
        base = y - H * 0.6 if i == 1 else y
        if i > 0:
            c.segment((PX - W, base), (PX + W, base), color="muted", width=0.4)
            c.segment((PX, y - H), (PX, y + H), color="muted", width=0.4)
        if i == 1:
            c.curve([(PX + p, base + q) for p, q in PAR], color=COL)
        if i == 2:
            c.point((PX, y), color=COL, r=2.2)
    c.text((0, 3 * STEP + 0.6), "radical ideals", pos="center", size="footnotesize")
    c.text((PX, 3 * STEP + 0.6), "varieties", pos="center", size="footnotesize")
