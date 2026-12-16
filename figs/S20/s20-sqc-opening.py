"""S20, Chapter 9, fig:sqc-opening (index.md).

A pyramid of oranges with 10 layers, seen from the side. Layer k from the top shows k oranges (circles of radius
0.5, centres at x = j - (k - 1)/2 for j = 0..k-1, rows 0.87 apart). At the right of row k stands its count k^2.
"""
from mhb.figlib import FULL, figure, tint

N = 10
DY = 0.87
counts = [k * k for k in range(1, N + 1)]
assert counts[-1] == 100 and len(counts) == N


@figure("s20-sqc-opening", size=(FULL * 0.8, 2.9), alt="A pyramid of oranges seen from the side. The top layer shows one orange, the next layer two, and so on down to ten oranges in the bottom layer. At the right of each layer is the number of oranges in that layer: 1, 4, 9, 16, 25, 36, 49, 64, 81 and 100.")
def opening(c):
    for k in range(1, N + 1):
        y = (N - k) * DY
        for j in range(k):
            x = j - (k - 1) / 2
            c.circle((x, y), 0.47, fill=tint("accent", 0.55), color="accent", width=0.6)
        c.segment((k / 2 + 0.2, y), (6.2, y), color="light", width=0.4)
        c.label((6.3, y), str(counts[k - 1]), pos="right", size="footnotesize")
    c.text((6.3, N * DY), "oranges", pos="right", size="footnotesize")
