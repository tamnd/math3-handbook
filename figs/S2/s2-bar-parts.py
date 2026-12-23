"""S2, Chapter 8, fig:bar-parts. The bar model of "Year 1 collects 236 bottle tops and Year 2 collects 358. How many do they collect together?": one bar cut into the parts 236 and 358, with the whole ? over a brace, and the names of the parts under the bar.

Method: bar() of the school kit with the parts in proportion; the names are text under the middle of each part. The code checks the whole 594.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import bar, kid

from s2kit import check

PARTS = (236, 358)
U = 0.012


ALT = ("One bar cut into two parts: a shaded part 236 on the left with Year 1 under it, and a longer part 358 on "
       "the right with Year 2 under it. A brace over the whole bar has a question mark.")


@figure("s2-bar-parts", size=(WIDE, 1.5), alt=ALT)
def parts(c):
    kid(c)
    check("whole", sum(PARTS), 594)
    bar(c, list(PARTS), [str(p) for p in PARTS], unit=U, total="?", math=False)
    x = 0
    for p, name in zip(PARTS, ("Year 1", "Year 2")):
        c.text(((x + p / 2) * U, -0.3), name, size="normalsize", color="muted")
        x += p
