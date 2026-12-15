"""P1, Chapter 4, fig:exp-lotus. Two ways to compute E[X^2] for X uniform on {-2, -1, 0, 1, 2}.

Panel (a): the probability mass function of X, with an arrow from each value x to g(x) = x^2 on a second line.
Panel (b): the probability mass function of Y = X^2, whose bars at 1 and 4 collect the bars at -1, 1 and at -2, 2.
The program checks that sum g(x) p_X(x) and sum y p_Y(y) both equal 2.
"""

from collections import defaultdict
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style, tint

XS = [-2, -1, 0, 1, 2]
PX = {x: Fr(1, 5) for x in XS}
PY = defaultdict(Fr)
for x in XS:
    PY[x * x] += PX[x]
assert dict(PY) == {4: Fr(2, 5), 1: Fr(2, 5), 0: Fr(1, 5)}
assert sum(x * x * PX[x] for x in XS) == 2 == sum(y * p for y, p in PY.items())
H = 2.0  # height of a bar per unit of probability
TOP = 1.45  # height of the line of the values of g

ALT = ("Two panels. (a) Five equal bars at -2, -1, 0, 1, 2. Above them a second line carries the values 0, 1, 4, "
       "and arrows go from -2 and 2 to 4, from -1 and 1 to 1, and from 0 to 0. (b) Three bars: at 0 of height 1/5, at "
       "1 and at 4 of height 2/5.")


def bar(c, x, p, lab):
    h = float(p) * H
    c.polygon([(x - 0.22, 0), (x + 0.22, 0), (x + 0.22, h), (x - 0.22, h)], fill=tint("accent", 0.75),
              color="accent", width=0.6)
    c.label((x, h), lab, pos="above", size="scriptsize", gap=1.2)


@figure("p1-lotus", size=(FULL, 2.2), panels=2, share=True, aspect="auto", alt=ALT)
def lotus(a, b):
    for x in XS:
        bar(a, x, PX[x], r"\tfrac15")
    a.number_line(-2, 4, labels=True, over=0.3)
    a.segment((-2.3, TOP), (4.3, TOP), color="ink", width=style.AXIS)
    for y in (0, 1, 4):
        a.tick((y, TOP), length=4)
        a.label((y, TOP), str(y), pos="above", size="footnotesize", gap=2)
    for x in XS:
        a.arrow((x, 0.62), (x * x, TOP - 0.06), color="muted", width=style.CTRL)
    a.label((4.3, TOP), "x^2", pos="right", size="footnotesize")
    a.label((4.3, 0), "x", pos="right", size="footnotesize")
    a.caption = "the values of $X$ and of $X^2$"
    for y, p in sorted(PY.items()):
        bar(b, y, p, rf"\tfrac{{{p.numerator}}}{{{p.denominator}}}")
    b.number_line(-2, 4, labels=True, over=0.3)
    b.label((4.3, 0), "y", pos="right", size="footnotesize")
    b.caption = "the law of $Y = X^2$"
