"""S15, Chapter 4, fig:sp-opening.

A square of side 51 = 50 + 1, not to scale: the part 50 is drawn 4 units long and the part 1 is drawn 0.6 units
long. The parts: 50 * 50 = 2500, two strips 50 * 1 = 50 (shaded), and 1 * 1 = 1.
"""
from mhb.figlib import HALF, figure, style

A, B = 4.0, 0.6   # drawn lengths of 50 and 1
assert 50 * 50 + 2 * 50 * 1 + 1 == 51 ** 2 == 2601


def rect(c, x0, y0, x1, y1, lab, k):
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=k, edge="ink")
    if lab:
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), lab, pos="center", size="footnotesize")


@figure("s15-sp-opening", size=(HALF, 2.0), alt="A large square split by one vertical and one horizontal line near its right and top edges. The large part is 2500, the two thin strips (shaded) are 50 each, and the small corner square is 1. Braces give the sides 50 and 1.")
def opening(c):
    rect(c, 0, 0, A, A, "2500", 0.95)
    rect(c, A, 0, A + B, A, "", 0.75)
    rect(c, 0, A, A, A + B, "", 0.75)
    rect(c, A, A, A + B, A + B, "", 0.95)
    c.label((A / 2, A + B / 2), "50", pos="center", size="scriptsize")
    c.label((A + B / 2, A / 2), "50", pos="center", size="scriptsize")
    c.label((A + B, A + B), "1", pos="above right", size="scriptsize")
    c.brace((A + B, -0.1), (A, -0.1), "1", size="footnotesize")
    c.brace((A, -0.1), (0, -0.1), "50", size="footnotesize")
    c.brace((-0.1, 0), (-0.1, A), "50", size="footnotesize")
    c.brace((-0.1, A), (-0.1, A + B), "1", size="footnotesize")
