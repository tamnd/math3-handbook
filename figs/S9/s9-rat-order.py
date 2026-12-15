"""S9, Chapter 1, fig:rat-order. The order of a ratio matters. (a) Juice to water 1 : 4, a weak drink. (b) Juice to
water 4 : 1, a strong drink. The boxes of juice are tinted and the boxes of water are white."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

PAIRS = [(1, 4), (4, 1)]


@figure("s9-rat-order", size=(FULL, 1.3), panels=2, share=True, alt="Two drinks as bars: 1 box of juice and 4 boxes of water, and 4 boxes of juice and 1 box of water.")
def order(a, b):
    for c, (j, w) in zip((a, b), PAIRS):
        ratio_bars(c, [("juice", j), ("water", w)], unit=0.7)
        c.caption = f"juice to water: ${j} : {w}$"
    assert PAIRS[0] == PAIRS[1][::-1]
