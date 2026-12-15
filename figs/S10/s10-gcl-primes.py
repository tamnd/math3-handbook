"""S10, Chapter 8, fig:gcl-primes. The prime factors of 360 = 2^3 x 3^2 x 5 and 84 = 2^2 x 3 x 7 in two
overlapping circles. The overlap holds the common primes 2, 2, 3, with product gcd = 12. All the primes together
give lcm = 2520."""

from collections import Counter
from math import gcd, lcm, prod

from mhb.figlib import figure
from s10kit_gcl import two_circles

A, B = 360, 84


def primes(n):
    out, d = [], 2
    while n > 1:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out


@figure("s10-gcl-primes", size=(3.4, 2.4), alt="Two overlapping circles. The left circle is marked 360 and the right circle 84. The overlap holds the primes 2, 2 and 3. The left part alone holds 2, 3 and 5. The right part alone holds 7.")
def primes_fig(c):
    pa, pb = Counter(primes(A)), Counter(primes(B))
    both = pa & pb
    left, right = pa - pb, pb - pa
    assert prod(both.elements()) == gcd(A, B) == 12
    assert prod(both.elements()) * prod(left.elements()) * prod(right.elements()) == lcm(A, B) == 2520
    two_circles(c, sorted(left.elements()), sorted(both.elements()), sorted(right.elements()), r=1.05, gap=1.3,
                names=(r"360", r"84"))
