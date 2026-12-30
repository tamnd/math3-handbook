"""G27, Chapter 1, fig:pean-lebesgue. Two approximations of Lebesgue's curve L, for n = 2 and n = 4.

For each word a_1 ... a_n in {0, 2} the interval of C_n has the left end 0.a_1...a_n 000... and the right end
0.a_1...a_n 222... in base 3. The program computes lambda at both ends with exact fractions, by the formula
eq:pean-lebesgue-map that sends the odd digits to x and the even digits to y. It checks that lambda maps the two ends of
each interval of C_n to the lower left and the upper right corner of a dyadic square of side 2^(-n/2), that these
squares are all the dyadic squares of that side, and that the gap segments, which are part of L, join the upper right
corner of one square to the lower left corner of the next, along a line of the grid. The squares are shaded and numbered in their order on I; L
fills each square.
"""

import itertools
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def lam(digits, tail):
    """lambda of 0.digits tail tail ... in base 3; digits and tail are 0 or 2."""
    xy = [Fr(0), Fr(0)]
    n = len(digits)
    for k in range(1, n + 1):
        xy[(k - 1) % 2] += Fr(digits[k - 1] // 2, 2 ** ((k + 1) // 2))
    if tail:
        # the places k > n carry the digit 2, so each coordinate gets the bits from the next place on
        for c in (0, 1):
            first = min(k for k in range(n + 1, n + 3) if (k - 1) % 2 == c)
            xy[c] += Fr(1, 2 ** ((first + 1) // 2 - 1))
    return tuple(xy)


def data(n):
    out = []
    for w in itertools.product((0, 2), repeat=n):
        out.append((lam(w, 0), lam(w, 2)))
    return out


D = {n: data(n) for n in (2, 4)}
for n, d in D.items():
    side = Fr(1, 2 ** (n // 2))
    corners = set()
    for lo, hi in d:
        assert hi[0] - lo[0] == side and hi[1] - lo[1] == side
        assert lo[0] % side == 0 and lo[1] % side == 0
        corners.add(lo)
    assert len(corners) == 4 ** (n // 2)
    for (lo, hi), (lo2, hi2) in zip(d, d[1:]):
        assert hi[0] == lo2[0] or hi[1] == lo2[1]          # each gap segment lies on a line of the grid
assert [lo for lo, hi in D[2]] == [(0, 0), (0, Fr(1, 2)), (Fr(1, 2), 0), (Fr(1, 2), Fr(1, 2))]

ALT = ("Two unit squares. The left one is cut into four shaded squares, numbered 1 to 4 in the order of the curve, "
       "the right one into sixteen, numbered 1 to 16. Arrows run beside the lines of the grid from the upper right "
       "corner of each square to the lower left corner of the next square.")


@figure("g27-pean-lebesgue", size=(FULL * 0.8, 2.1), panels=2, alt=ALT)
def plot(a, b):
    for n, c in ((2, a), (4, b)):
        side = 1 / 2 ** (n // 2)
        for m, (lo, hi) in enumerate(D[n]):
            x0, y0 = float(lo[0]), float(lo[1])
            c.region([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], color="accent", k=0.88,
                     edge="light", width=0.4)
            c.label((x0 + side / 2, y0 + side / 2), str(m + 1), pos="center",
                    size="footnotesize" if n == 2 else "scriptsize")
        eps = 0.025 if n == 2 else 0.012                    # the arrows run a little beside the grid lines
        for (lo, hi), (lo2, hi2) in zip(D[n], D[n][1:]):
            p, q = (float(hi[0]), float(hi[1])), (float(lo2[0]), float(lo2[1]))
            ln = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
            nx, ny = -(q[1] - p[1]) / ln * eps, (q[0] - p[0]) / ln * eps
            c.arrow((p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), color="ink", width=0.8)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
        c.label((0.5, -0.02), f"n = {n}", pos="below", size="footnotesize")
        c.view(-0.04, 1.04, -0.16, 1.04)
