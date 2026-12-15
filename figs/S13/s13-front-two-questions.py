"""S13, front matter, fig:front-two-questions. The two questions of the book: (a) a dot plot of the minutes that
20 pupils need to get to school, with the median marked; (b) a tree of the four outcomes of two coins."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot, median, tree

TIMES = [4, 6, 8, 8, 10, 10, 10, 12, 12, 12, 14, 16, 16, 16, 16, 18, 20, 22, 26, 44]


@figure("s13-front-two-questions", size=(FULL, 2.0), alt="Two pictures side by side. (a) A dot plot of the minutes that 20 pupils need to get to school, on a scale from 0 to 45. Most dots lie between 4 and 26, the tallest column has four dots at 16, and one dot sits far to the right, at 44. A dashed mark shows the median at 13. (b) A tree for two coins: two branches H and T, and from each of them two more branches H and T, ending in the four outcomes HH, HT, TH and TT.")
def two_questions(c):
    assert len(TIMES) == 20 and median(TIMES) == 13
    X = axis(c, 0, 45, ux=0.068, step=5, every=1, name="minutes to school")
    dotplot(c, TIMES, X, gap=0.15, r=1.7)
    m = median(TIMES)
    c.path([(X(m), -0.05), (X(m), 1.0)], color="ink", width=0.7, dash="dashed")
    c.label((X(m), 1.0), r"\text{median } 13", pos="above", size="scriptsize", gap=1)
    c.text((X(22.5), -0.8), "(a) how long?", pos="center", size="footnotesize")
    out = tree(c, [[r"\mathrm{H}", r"\mathrm{T}"], [r"\mathrm{H}", r"\mathrm{T}"]], at=(4.0, 0.55), dx=0.75, dy=0.36,
               leaf=lambda p: r"\mathrm{" + "".join(x[-2] for x in p) + "}")
    assert len(out) == 4
    c.text((4.75, -0.8), "(b) two coins", pos="center", size="footnotesize")
