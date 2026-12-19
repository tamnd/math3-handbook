"""S15, Chapter 4, fig:sp-odd-numbers.

A square of 5 by 5 dots. Layer k (k = 0..4) is the set of dots (i, j) with max(i, j) = k; it is an L shape with
2k + 1 dots, drawn as an L-shaped band, the bands in two shades by turns. The count of each layer is written at
the left end of its top row (the outer corner touches the next band, so a label there would sit on it).
"""
from mhb.figlib import HALF, figure, style

N = 5
layers = [[(i, j) for i in range(N) for j in range(N) if max(i, j) == k] for k in range(N)]
assert [len(L) for L in layers] == [1, 3, 5, 7, 9] and sum(map(len, layers)) == N * N
G = 0.42   # half the width of a band


@figure("s15-sp-odd-numbers", size=(HALF, 2.0), alt="A square of 5 rows of 5 dots. L-shaped bands in two shades join the dots into layers around the lower left corner: 1 dot, then 3, 5, 7 and 9 dots.")
def odd(c):
    for k in range(N):
        band = [(-G, k - G), (k - G, k - G), (k - G, -G), (k + G, -G), (k + G, k + G), (-G, k + G)]
        c.region(band, color="accent", k=0.72 if k % 2 == 0 else 0.92, edge="accent")
        c.label((-G, k), str(2 * k + 1), pos="left", size="footnotesize", color="accent")
    for L in layers:
        for p in L:
            c.point(p, r=2.2)
