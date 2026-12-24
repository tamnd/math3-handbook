"""S20, Chapter 9, fig:sqc-split-layers (05-sqc-mixed.md).

The square layers k = 1..4 of a square pyramid, k by k balls (column j, row i from the bottom, both from 1). The
balls with j <= i (T_k of them) are dark, the balls with j > i (T_{k-1} of them) are light. So k^2 = T_k + T_{k-1}.
"""
from mhb.figlib import FULL, figure, tint

for k in range(1, 5):
    dark = sum(1 for i in range(1, k + 1) for j in range(1, k + 1) if j <= i)
    light = k * k - dark
    assert dark == k * (k + 1) // 2 and light == (k - 1) * k // 2


@figure("s20-sqc-split-layers", size=(FULL * 0.75, 1.6), alt="Four squares of balls: 1, 2 by 2, 3 by 3 and 4 by 4. In each square a staircase of dark balls, on and above the diagonal from the bottom left to the top right, holds 1, 3, 6 and 10 balls. The light balls below the diagonal number 0, 1, 3 and 6.")
def split_layers(c):
    x0 = 0.0
    for k in range(1, 5):
        for i in range(1, k + 1):
            for j in range(1, k + 1):
                kk = 0.35 if j <= i else 0.85
                c.circle((x0 + j - 0.5, i - 0.5), 0.45, fill=tint("accent", kk), color="accent", width=0.6)
        c.label((x0 + k / 2, 0), f"{k * k} = {k * (k + 1) // 2} + {(k - 1) * k // 2}", pos="below",
                size="footnotesize")
        x0 += k + 1.2
