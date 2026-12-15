"""S9, Chapter 1, fig:rat-share-known. Two problems where the total is not given. (a) Mai and Leo have shells in the
ratio 5 : 3, and Mai has 12 more: the 2 extra boxes are 12, so a box is 6. (b) The ratio of Leo's money to Mai's
is 2 : 5, and Leo has 14: the 2 boxes are 14, so a box is 7."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

U, H, GAP = 0.62, 0.55, 0.3


@figure("s9-rat-share-known", size=(FULL, 1.45), panels=2, share=True, alt="Left: bars of 5 and 3 boxes with a brace of 12 over the 2 extra boxes. Right: bars of 2 and 5 boxes with a brace of 14 under the 2 boxes.")
def known(a, b):
    m, l, more = 5, 3, 12
    assert more % (m - l) == 0
    ratio_bars(a, [("Mai", m), ("Leo", l)], unit=U, h=H, gap=GAP)
    a.brace((l * U, H + 0.1), (m * U, H + 0.1), str(more), size="normalsize")
    a.caption = r"$5 : 3$, Mai has 12 more"
    lo, ma, known_ = 2, 5, 14
    assert known_ % lo == 0
    ratio_bars(b, [("Leo", lo), ("Mai", ma)], unit=U, h=H, gap=GAP)
    b.brace((0, H + 0.1), (lo * U, H + 0.1), str(known_), size="normalsize")
    b.caption = r"$2 : 5$, Leo has 14"
