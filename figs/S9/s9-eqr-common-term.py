"""S9, Chapter 2, fig:eqr-common-term. Compare 2 : 3 with 3 : 5 by a common first term: 2 : 3 is 6 : 9 and 3 : 5 is
6 : 10. With the same 6 cups of squash, jug B has more water, so jug A is stronger."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

A, B, K = (2, 3), (3, 5), (3, 2)


@figure("s9-eqr-common-term", size=(FULL, 1.3), panels=2, ratios=(1, 1.1), share=True, alt="Bars of 6 cups of squash and 9 cups of water for jug A, and 6 cups of squash and 10 cups of water for jug B.")
def common(a, b):
    sa, wa = A[0] * K[0], A[1] * K[0]
    sb, wb = B[0] * K[1], B[1] * K[1]
    assert sa == sb == 6 and wa < wb
    for c, (sq, w), name in ((a, (sa, wa), "A"), (b, (sb, wb), "B")):
        ratio_bars(c, [("squash", sq), ("water", w)], unit=0.4, h=0.5, gap=0.3)
        c.caption = f"jug {name}: ${sq} : {w}$"
