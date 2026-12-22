"""A7, Chapter 6, fig:nlst-normalization. The real points of the cusp y^2 = x^3 over the x-axis.

The program checks the drawn points against the equation, and counts the real points over x = 0, 1/2, 1 (one, two and
two) and over x = -1/2, -1 (none).
"""

from mhb.figlib import WIDE, figure, tint

XS = [1.35 * (k / 60) ** 1.4 for k in range(61)]
CUSP = [[(x, s * x ** 1.5) for x in XS] for s in (1, -1)]
for branch in CUSP:
    assert all(abs(y * y - x ** 3) < 1e-12 for x, y in branch)


def over(x):
    """The real points of the cusp over x."""
    return [] if x < 0 else sorted({x ** 1.5, -(x ** 1.5)})


assert [len(over(x)) for x in (-1, -0.5, 0, 0.5, 1)] == [0, 0, 1, 2, 2]

ALT = ("The cusp, two arcs that open to the right from a sharp point. Below it a horizontal line. Dashed vertical lines rise "
       "from three points of the line. The first meets the cusp at the sharp point only, and the other two meet it in "
       "two points each. To the left of the sharp point there is no curve over the line.")

COL = "accent"
Y0 = -2.2


@figure("a7-nlst-normalization", size=(WIDE * 0.65, 2.4), alt=ALT)
def cusp(c):
    c.arrow((-1.3, Y0), (1.7, Y0), color=tint(COL, 0.45), width=1.4)
    c.label((1.7, Y0), "x", pos="right", size="footnotesize")
    for branch in CUSP:
        c.curve(branch, color=COL)
    for x, name in ((0.0, "0"), (0.5, None), (1.0, "1")):
        top = max(over(x))
        c.segment((x, Y0), (x, top), color="muted", width=0.5, dash="dashed")
        for y in over(x):
            c.point((x, y), color=COL, r=2.0)
        c.point((x, Y0), name, pos="below", color="ink", size="footnotesize")
    c.label((1.35, 1.35 ** 1.5), "y^2 = x^3", pos="right", size="footnotesize")
