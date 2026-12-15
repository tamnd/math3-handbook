"""S14, Chapter 1, fig:fn-opening. The rule of the bike rental as two machines: the hours go in, the first machine
multiplies by 4, the second adds 6, and the cost comes out. Under the belts, the case of 7 hours."""

from mhb.figlib import FULL, figure
from mhb.figlib.school import machine

H = 7


@figure("s14-fn-opening", size=(FULL * 0.8, 1.9), alt="A row of two machines joined by arrows. The letter h goes into the first machine, which says times 4. Out comes 4h, which goes into the second machine, which says plus 6. Out comes 4h + 6. Under the arrows, in colour: 7, then 28, then 34.")
def opening(c):
    assert 4 * H + 6 == 34
    mids = machine(c, [r"\times 4", "+ 6"], ["h", "4h", "4h + 6"], under=[str(H), str(4 * H), str(4 * H + 6)])
    c.text((mids[0], -0.75), "hours", pos="below", size="footnotesize")
    c.text((mids[-1], -0.75), "cost", pos="below", size="footnotesize")
