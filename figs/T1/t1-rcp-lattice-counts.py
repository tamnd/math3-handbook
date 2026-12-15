"""T1, Chapter 4, fig:rcp-lattice-counts. The lattice count for p = 5 and q = 7.

The rectangle 1 <= x <= 2, 1 <= y <= 3 has six points. The diagonal 5y = 7x leaves (1, 1), (2, 1), (2, 2) below it and
(1, 2), (1, 3), (2, 3) above it. Every point carries its coordinates. The program checks the two counts against the
sums of integer parts and the Legendre symbols (7/5) = (5/7) = -1.
"""

from mhb.figlib import figure

P, Q = 5, 7
H, K = (P - 1) // 2, (Q - 1) // 2
BELOW = [(x, y) for x in range(1, H + 1) for y in range(1, K + 1) if P * y < Q * x]
ABOVE = [(x, y) for x in range(1, H + 1) for y in range(1, K + 1) if P * y > Q * x]
assert BELOW == [(1, 1), (2, 1), (2, 2)] and ABOVE == [(1, 2), (1, 3), (2, 3)]
assert sum(Q * x // P for x in range(1, H + 1)) == 3 and sum(P * y // Q for y in range(1, K + 1)) == 3
assert pow(7, 2, 5) == 4 and pow(5, 3, 7) == 6

ALT = ("Six lattice points in a rectangle with x equal to 1 or 2 and y from 1 to 3, each labelled with its "
       "coordinates. The line 5y = 7x through the origin separates three filled blue points below it from three "
       "hollow orange points above it.")


@figure("t1-rcp-lattice-counts", size=(2.0, 2.4), alt=ALT)
def rect(c):
    s = 0.6
    c.segment((0, 0), (2.9 * s, 0), color="muted", width=0.4)
    c.segment((0, 0), (0, 3.8 * s), color="muted", width=0.4)
    c.polygon([(0.5 * s, 0.5 * s), (2.5 * s, 0.5 * s), (2.5 * s, 3.5 * s), (0.5 * s, 3.5 * s)], color="light",
              width=0.5)
    c.segment((0, 0), (2.5 * s, 2.5 * s * Q / P), color="ink", width=0.8)
    for x, y in BELOW:
        c.point((x * s, y * s), color="series1", r=2.2)
        c.label((x * s, y * s), f"({x}, {y})", pos="right", size="scriptsize")
    for x, y in ABOVE:
        c.point((x * s, y * s), color="series2", r=2.2, hollow=True)
        c.label((x * s, y * s), f"({x}, {y})", pos="left", size="scriptsize")
    c.label((2.5 * s, 2.5 * s * Q / P), r"5y = 7x", pos="right", size="scriptsize")
