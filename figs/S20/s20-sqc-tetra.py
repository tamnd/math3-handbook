"""S20, Chapter 9, fig:sqc-tetra (05-sqc-mixed.md).

The four layers of a triangular pile of balls with 4 layers, seen from above: triangles of 1, 3, 6 and 10 balls
(row r of a layer has r balls, rows 0.87 apart, so the balls touch), side by side. Below each layer is its count T_k.
The pile has 1 + 3 + 6 + 10 = 20 balls.
"""
from mhb.figlib import FULL, figure, tint

layers = [k * (k + 1) // 2 for k in range(1, 5)]
assert layers == [1, 3, 6, 10] and sum(layers) == 20


@figure("s20-sqc-tetra", size=(FULL * 0.75, 1.5), alt="Four triangles of balls seen from above, side by side: 1 ball, 3 balls, 6 balls and 10 balls. Below them are the counts 1, 3, 6 and 10.")
def tetra(c):
    x0 = 0.0
    for k in range(1, 5):
        for r in range(1, k + 1):
            y = (k - r) * 0.87 + 0.5
            for j in range(r):
                c.circle((x0 + k / 2 + j - (r - 1) / 2, y), 0.45, fill=tint("accent", 0.55), color="accent",
                         width=0.6)
        c.label((x0 + k / 2, 0), str(layers[k - 1]), pos="below", size="footnotesize")
        x0 += k + 1
