"""S9, Chapter 9, fig:prp-k. A tap gives 3 L each minute: on a double number line every number of litres is 3 times
the number of minutes over it. Arrows down are times 3 and an arrow up is divided by 3."""

from mhb.figlib import FULL, figure
from _s9 import double_line

GAP = 1.6


@figure("s9-prp-k", size=(FULL, 1.5), alt="A double number line with minutes 0, 1, 2 and 5 over litres 0, 3, 6 and 15. Arrows down from 1 to 3 and from 5 to 15 are labelled times 3; an arrow up from 6 to 2 is labelled divided by 3.")
def k(c):
    xs = double_line(c, [0, 1, 2, 5], [0, 3, 6, 15], length=9.0, gap=GAP, names=("minutes", "litres"))
    yt, yb = GAP / 2 - 0.2, -GAP / 2 + 0.2
    for i, down in ((1, True), (2, False), (3, True)):
        x = xs[i] + 0.22
        a, b = ((x, yt), (x, yb)) if down else ((x, yb), (x, yt))
        c.path([a, b], color="accent", width=0.8, arrow="->")
        c.label((x, 0), r"\times 3" if down else r"\div 3", pos="right", size="footnotesize", color="accent", gap=1.5)
