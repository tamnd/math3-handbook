"""F3, Chapter 3, fig:wo-omega-squared-q. omega squared as an increasing set of rationals in [0, 1).

The j-th copy of omega fills the interval [1 - 2**-j, 1 - 2**-(j+1)), and its k-th point is at
1 - 2**-j + 2**-(j+1) * (1 - 2**-k). Each point is a rational number with a power of 2 as denominator. The program
checks with exact fractions that the map from pairs (j, k) in lexicographic order to these numbers is increasing.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def place(j, k):
    return 1 - Fr(1, 2 ** j) + Fr(1, 2 ** (j + 1)) * (1 - Fr(1, 2 ** k))


PAIRS = [(j, k) for j in range(7) for k in range(9 - j)]
VALS = [place(j, k) for j, k in PAIRS]
assert all(a < b for a, b in zip(VALS, VALS[1:]))   # lexicographic order goes to the order of Q
assert all(v < 1 for v in VALS)
W = 10.0

ALT = ("A number line from 0 to 1 with ticks at 0, one half, three quarters and seven eighths. Between 0 and one half "
       "a copy of omega crowds toward one half; between one half and three quarters a second copy crowds toward three "
       "quarters, and so on. The copies get shorter and crowd toward 1, which is not reached.")


@figure("f3-wo-omega-squared-q", size=(FULL, 0.85), alt=ALT)
def omega_squared(c):
    c.segment((0, 0), (W, 0), color="muted")
    for t, x in [("0", 0), (r"\tfrac{1}{2}", 0.5), (r"\tfrac{3}{4}", 0.75), (r"\tfrac{7}{8}", 0.875), ("1", 1)]:
        c.tick((W * x, 0), length=5)
        c.label((W * x, 0), t, pos="below", size="small")
    for (j, k), v in zip(PAIRS, VALS):
        c.point((W * float(v), 0), r=1.4 if j < 3 and k < 5 else 0.8, color="series1" if j % 2 == 0 else "series2")
