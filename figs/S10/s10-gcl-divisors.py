"""S10, Chapter 8, fig:gcl-divisors. The divisors of 12 and of 18 in two overlapping circles. The common divisors
1, 2, 3 and 6 are in the overlap, and the largest of them is gcd(12, 18) = 6."""

from math import gcd

from mhb.figlib import figure
from s10kit_gcl import two_circles

A, B = 12, 18


def divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@figure("s10-gcl-divisors", size=(3.2, 2.2), alt="Two overlapping circles. The left circle is marked divisors of 12, and the right circle divisors of 18. The overlap holds 1, 2, 3 and 6. The left part alone holds 4 and 12. The right part alone holds 9 and 18.")
def divisors(c):
    da, db = divs(A), divs(B)
    both = [d for d in da if d in db]
    assert both == [1, 2, 3, 6] and max(both) == gcd(A, B)
    two_circles(c, [d for d in da if d not in both], both, [d for d in db if d not in both], r=1.0, gap=1.25,
                names=(r"\text{divisors of } 12", r"\text{divisors of } 18"))
