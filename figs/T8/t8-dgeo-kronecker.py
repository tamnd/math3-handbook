"""T8, Chapter 1, fig:dgeo-kronecker. The multiples of (sqrt 2, sqrt 3) and of (sqrt 2, 1 - sqrt 2) modulo 1.

The program computes the first 700 multiples with integers of 30 digits. It checks that each of the 100 squares of side
1/10 has a point of the first kind, and that the coordinates of each point of the second kind have the sum 1.
"""

from math import isqrt

from mhb.figlib import FULL, figure

S = 10**30
R2, R3 = isqrt(2 * S * S), isqrt(3 * S * S)


def points(b):
    return [(q * R2 % S / S, q * b % S / S) for q in range(1, 701)]


FREE, LINE = points(R3), points(S - R2)
assert len({(int(10 * x), int(10 * y)) for x, y in FREE}) == 100
assert all(abs(x + y - 1) < 1e-12 for x, y in LINE)

ALT = ("Two unit squares. In the left one 700 small dots and 100 large dots are spread over the whole square. In the "
       "right one all dots are on the diagonal from the corner at the top left to the corner at the bottom right.")


@figure("t8-dgeo-kronecker", size=(FULL, 2.65), panels=2, alt=ALT)
def plot(a, b):
    for c, pts in ((a, FREE), (b, LINE)):
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.5)
        for p in pts[100:]:
            c.point(p, color="muted", r=0.6)
        for p in pts[:100]:
            c.point(p, color="accent", r=1.6)
        c.label((0, 0), "0", pos="below left", size="footnotesize", gap=2)
        c.label((1, 0), "1", pos="below", size="footnotesize", gap=3)
        c.label((0, 1), "1", pos="left", size="footnotesize", gap=3)
