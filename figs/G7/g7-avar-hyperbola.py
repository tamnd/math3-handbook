"""G7, Chapter 1, fig:avar-hyperbola. The hyperbola xs = 1 above the line, and the open set D(x) of the line.

The program checks that each marked x has the one solution s = 1/x and that x = 0 has none.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure

XS = [F(-2), F(-1), F(-1, 2), F(1, 2), F(1), F(2)]
CAND = [F(a, b) for a in range(-8, 9) for b in range(1, 5)]
for x in XS:
    assert {s for s in CAND if x * s == 1} == {1 / x}
assert not [s for s in CAND if 0 * s == 1]

ALT = ("The two branches of the hyperbola xs = 1 over a horizontal line, the x-axis. Dashed vertical segments join the "
       "points x = -2, -1, -1/2, 1/2, 1 and 2 of the axis to the points of the curve over them. The axis has an open dot "
       "at 0, over which there is no point of the curve.")


@figure("g7-avar-hyperbola", size=(WIDE * 0.75, 2.6), alt=ALT)
def hyperbola(c):
    for sign in (1, -1):
        c.curve([(sign * x, sign / x) for x in (0.42 + 2.1 * (k / 80) ** 1.5 for k in range(81))], color="accent")
    c.segment((-2.7, 0), (2.7, 0), color="ink", width=0.8)
    for x in map(float, XS):
        c.segment((x, 0), (x, 1 / x), color="muted", width=0.5, dash="dashed")
        c.point((x, 1 / x), color="accent")
        c.point((x, 0), color="ink")
    c.point((0, 0), "0", pos="below left", color="ink", hollow=True, r=2.2, size="footnotesize")
    c.label((2.7, 0), "x", pos="right", size="footnotesize")
    c.label((0.42, 2.38), "xs = 1", pos="right", size="footnotesize")
