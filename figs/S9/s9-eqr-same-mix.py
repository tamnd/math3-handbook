"""S9, Chapter 2, fig:eqr-same-mix. Why 2 : 3 and 4 : 6 are the same mix. (a) The bars of 2 : 3. (b) The same bars
with each box cut into two equal halves: now 4 halves of squash for every 6 halves of water. The bars have not
changed, so the drink has not changed."""

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

SQ, WA, CUT = 2, 3, 2
U, H, GAP = 1.0, 0.55, 0.3


@figure("s9-eqr-same-mix", size=(FULL, 1.3), panels=2, share=True, alt="Bars of 2 and 3 boxes; then the same bars with each box cut in half, giving 4 and 6 smaller boxes.")
def same_mix(a, b):
    ratio_bars(a, [("squash", SQ), ("water", WA)], unit=U, h=H, gap=GAP)
    a.caption = r"$2 : 3$"
    ys = ratio_bars(b, [("squash", SQ), ("water", WA)], unit=U, h=H, gap=GAP)
    for (n, yc) in zip((SQ, WA), ys):
        for k in range(n):
            for j in range(1, CUT):
                x = (k + j / CUT) * U
                b.path([(x, yc - H / 2), (x, yc + H / 2)], color="ink", width=0.5, dash="dashed")
    b.caption = rf"each box cut in two: ${SQ * CUT} : {WA * CUT}$"
    assert SQ * CUT * WA == WA * CUT * SQ
