"""S9, Chapter 1, fig:rat-bars. The ratio 3 : 2 of flour (cups) to eggs as bars of equal boxes. (a) One batch: each
box is 1. (b) Three batches: each box is 3, so the bars are 9 cups and 6 eggs. The totals are computed."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

CUPS, EGGS = 3, 2


@figure("s9-rat-bars", size=(FULL, 1.3), panels=2, share=True, alt="Bars of 3 boxes for flour and 2 boxes for eggs. In the first panel each box is 1; in the second each box is 3, so 9 cups and 6 eggs.")
def bars(a, b):
    for c, box in ((a, 1), (b, 3)):
        ratio_bars(c, [("cups", CUPS), ("eggs", EGGS)], unit=0.85, unit_label=str(box),
                   totals=[str(CUPS * box), str(EGGS * box)])
    a.caption = "one batch: each box is 1"
    b.caption = "three batches: each box is 3"
    assert (CUPS * 3, EGGS * 3) == (9, 6)
