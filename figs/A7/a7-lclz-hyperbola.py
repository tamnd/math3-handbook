"""A7, Chapter 2, fig:lclz-hyperbola. The fibres of the projection of the hyperbola xy = 1 to the x-line.

The ring map k[x] -> k[x, y]/(xy - 1) gives the projection (a, b) -> a. Over a point a != 0 the fibre is the one
point (a, 1/a); over a = 0 it is empty, since k[y]/(0 y - 1) = 0. The program checks both on sample values.
"""

from mhb.figlib import WIDE, figure, tint

AS = [-2.0, -1.0, -0.5, 0.5, 1.0, 2.0]
for a in AS:
    sols = [b for b in (1 / a, -1 / a) if abs(a * b - 1) < 1e-12]
    assert sols == [1 / a]   # one point over a
assert all(0 * b - 1 != 0 for b in range(-5, 6))   # no point over 0

ALT = ("The hyperbola xy = 1, two branches in the upper right and lower left. Below it, a horizontal line, the "
       "x-line. Dashed vertical lines over x = -2, -1, -1/2, 1/2, 1 and 2 each meet the hyperbola in one dot. A dashed "
       "vertical line over x = 0 meets nothing, and the label under its foot reads 'empty fibre over 0'.")

COL = "accent"
Y0 = -2.6


@figure("a7-lclz-hyperbola", size=(WIDE * 0.75, 2.4), alt=ALT)
def hyperbola(c):
    for sign in (1, -1):
        xs = [sign * (0.42 + 2.0 * (k / 80) ** 1.5) for k in range(81)]
        c.curve([(x, 1 / x) for x in xs], color=COL)
    c.segment((-2.5, Y0), (2.5, Y0), color=tint(COL, 0.45), width=1.4)
    c.label((2.5, Y0), r"\operatorname{Spec} k[x]", pos="right", size="footnotesize")
    for a in AS:
        c.segment((a, Y0), (a, 2.4), color="muted", width=0.4, dash="dashed")
        c.point((a, 1 / a), color=COL)
        c.point((a, Y0), color=COL)
    c.segment((0, Y0), (0, 2.4), color="ink", width=0.6, dash="dashed")
    c.point((0, Y0), color="ink", hollow=True)
    c.label((0, 2.4), "xy = 1", pos="above", size="footnotesize")
    c.text((0, Y0 - 0.15), "empty fibre over 0", pos="below", size="footnotesize")
