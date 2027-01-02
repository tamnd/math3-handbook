"""G11, Chapter 2, fig:swhc-pascal. Pascal's triangle modulo 2, rows 0 to 17.

The entry j of row m is the binomial coefficient C(m, j). It is drawn as a square with centre (j - m/2, -m), dark when C(m, j) is
odd. Row n + 1 lists the coefficients of w(T RP^n) = (1 + a)^(n+1). The program checks the parity of math.comb against the rule of
Lucas (C(m, j) is odd exactly if the binary digits of j are among those of m), and that the rows m >= 1 with exactly two odd
entries are the rows m = 1, 2, 4, 8, 16. Row 1 is the case n = 0; the rows 2, 4, 8 and 16 are marked.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

ROWS = 18
S = 0.42                      # half the side of a square; the step between squares is 1
MARK = (2, 4, 8, 16)


def odd(m, j):
    return math.comb(m, j) % 2 == 1


for m in range(ROWS):
    for j in range(m + 1):
        assert odd(m, j) == ((j & ~m) == 0)                      # the rule of Lucas
TWO = [m for m in range(1, ROWS) if sum(odd(m, j) for j in range(m + 1)) == 2]
assert TWO == [1, 2, 4, 8, 16]
assert all(odd(m, 0) and odd(m, m) for m in range(ROWS))

ALT = ("A triangle of small squares in eighteen rows, numbered 0 to 17 at the left. Row m has m + 1 squares. A square is dark when "
       "the binomial coefficient is odd and light when it is even. The dark squares form a pattern of triangles inside triangles. "
       "The rows 2, 4, 8 and 16 are marked in a second colour, and in each of them only the two end squares are dark.")


@figure("g11-swhc-pascal", size=(FULL, 3.3), alt=ALT)
def pascal(a):
    for m in range(ROWS):
        hot = m in MARK
        for j in range(m + 1):
            x, y = j - m / 2, -m
            sq = [(x - S, y - S), (x + S, y - S), (x + S, y + S), (x - S, y + S)]
            if odd(m, j):
                a.path(sq, color=None, closed=True, fill="series2" if hot else "series1")
            else:
                a.path(sq, color=None, closed=True, fill=tint("muted", 0.8))
        a.label((-m / 2 - 0.9, -m), str(m), pos="left", color="series2" if hot else "muted", size="footnotesize", gap=1)
