"""S20, Chapter 9, fig:sqc-layers (02-sqc-squares-proof.md).

The four layers of a square pyramid of balls with 4 layers, seen from above: squares of k by k balls for k = 1..4,
side by side with a gap of 1. Below each layer is its count k^2. The pyramid has 1 + 4 + 9 + 16 = 30 balls.
"""
from mhb.figlib import FULL, figure, tint

layers = [k * k for k in range(1, 5)]
assert sum(layers) == 30


@figure("s20-sqc-layers", size=(FULL * 0.75, 1.5), alt="Four squares of balls seen from above, side by side: 1 ball, 2 by 2 balls, 3 by 3 balls and 4 by 4 balls. Below them are the counts 1, 4, 9 and 16.")
def layers_fig(c):
    x0 = 0.0
    for k in range(1, 5):
        for i in range(k):
            for j in range(k):
                c.circle((x0 + i + 0.5, j + 0.5), 0.45, fill=tint("accent", 0.55), color="accent", width=0.6)
        c.label((x0 + k / 2, 0), str(k * k), pos="below", size="footnotesize")
        x0 += k + 1
