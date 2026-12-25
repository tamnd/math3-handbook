"""N10, Chapter 6, fig:rotn-three-distance. The gaps between the points j alpha mod 1, 0 <= j < N, for the golden
ratio alpha = (sqrt 5 - 1)/2 and 2 <= N <= 40 (prop:rotn-three-distance).

The program checks that for each N there are at most three distinct lengths, that there are two exactly when N is a
Fibonacci number 2, 3, 5, 8, 13, 21, 34, and that every length is a power alpha^j of alpha. The lengths are drawn as
dots at the height log10 of the length.
"""

import math

from n10rotn import GOLDEN, distinct, gaps

from mhb.figlib import WIDE, figure, style

NS = range(2, 41)
FIB = {2, 3, 5, 8, 13, 21, 34}
LENS = {}
for n in NS:
    d = distinct(gaps(GOLDEN, n), 1e-9)
    assert len(d) <= 3, (n, d)
    assert (len(d) == 2) == (n in FIB), (n, d)
    for x in d:
        j = math.log(x) / math.log(GOLDEN)
        assert abs(j - round(j)) < 1e-6, (n, x)
    LENS[n] = d
LOW = min(min(d) for d in LENS.values())
assert abs(math.log(LOW) / math.log(GOLDEN) - 9) < 1e-6

ALT = ("Dots over N from 2 to 40 on a logarithmic scale of length; at each N there are two or three dots on a few "
       "fixed levels, the powers of 0.618 from 0.618 down to 0.618 to the 9th, and the lowest level drops each time "
       "N passes a Fibonacci number. The Fibonacci values of N carry two dots, the others three.")


@figure("n10-rotn-three-distance", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def three_distance(c):
    lo = math.log10(LOW)
    c.view(-3, 44, lo - 0.25, 0.25)
    js = list(range(1, 10))
    c.axes(0, 40, lo - 0.1, -0.9, xlabel="N", ylabel="", xticks=[10, 20, 30, 40],
           yticks=[math.log10(GOLDEN ** j) for j in js[::2]],
           yticklabels=["\\alpha" if j == 1 else f"\\alpha^{j}" for j in js[::2]],
           origin=(0, lo - 0.1), zero="", over=1)
    for j in js:
        y = math.log10(GOLDEN ** j)
        c.path([(0, y), (40, y)], color="light", width=style.GRID)
    for n, d in LENS.items():
        for x in d:
            c.point((n, math.log10(x)), color="accent" if n in FIB else "ink", r=1.3)
