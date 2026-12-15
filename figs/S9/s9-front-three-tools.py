"""S9, front matter, fig:front-three-tools. One ratio, 3 cups of flour for every 2 eggs, in the three tools of the
book: (a) a ratio table, (b) a double number line, (c) the graph of y = (3/2) x for x eggs and y cups.

The same pairs (2, 3), (4, 6), (6, 9) feed each panel, and the helpers assert that they are in one ratio."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line, proportional_graph, ratio_table

EGGS = [2, 4, 6]
CUPS = [3, 6, 9]
K = Fraction(3, 2)


@figure("s9-front-three-tools", size=(FULL, 1.8), panels=3, ratios=(1.25, 1.25, 0.8), share=False, alt="The ratio of 3 cups of flour to 2 eggs as a table, as a double number line and as points on a line through 0.")
def three_tools(a, b, c):
    assert all(Fraction(y, x) == K for x, y in zip(EGGS, CUPS))
    ratio_table(a, ["eggs", "cups"], list(zip(EGGS, CUPS)), name_w=1.5, cell=(1.0, 0.7),
                ops_top=[(0, 1, r"\times 2"), (1, 2, r"\times 1.5")])
    a.caption = "a ratio table"
    double_line(b, [0, *EGGS], [0, *CUPS], length=5.0, names=("eggs", "cups"), marked=(1,), gap=1.4)
    b.caption = "a double number line"
    proportional_graph(c, EGGS, K, xmax=6, ymax=9, xstep=2, ystep=3, sx=0.42, sy=0.28, xname="eggs",
                       yname="cups")
    c.caption = r"$y = \tfrac{3}{2}x$"
