"""S20, Chapter 8, fig:dmn-race (04-dmn-divisibility.md).

Axes for n from 0 to 8 and values from 0 to 260, drawn with y scaled by S = 1/32. Filled dots at (n, 2^n) and rings at (n, n^2) for n = 1..8.
For n >= 5 the dot is above the ring; at n = 2 and n = 4 they coincide; at n = 3 the ring is above.
"""
from mhb.figlib import figure

S = 1 / 32

N = range(1, 9)
assert [n for n in N if 2 ** n > n * n] == [1, 5, 6, 7, 8] and [n for n in N if 2 ** n == n * n] == [2, 4]


@figure("s20-dmn-race", size=(3.6, 2.6), alt="A graph with n from 1 to 8 across and values up to 256 up. Filled dots show 2 to the n and rings show n squared. Up to n equal to 4 they stay close together near the bottom. From n equal to 5 the dots rise far above the rings: 256 against 64 at n equal to 8.")
def race(c):
    ys = [0, 64, 128, 192, 256]
    c.axes(0, 8.4, 0, 260 * S, xlabel="n", ylabel="", xticks=list(N), yticks=[y * S for y in ys],
           yticklabels=[str(y) for y in ys])
    for n in N:
        c.point((n, n * n * S), hollow=True, color="ink", r=2.2)
        c.point((n, 2 ** n * S), color="accent", r=1.9)
    c.label((8, 256 * S), "2^n", pos="left")
    c.label((8, 64 * S), "n^2", pos="above")
