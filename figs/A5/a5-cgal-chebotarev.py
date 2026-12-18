"""A5, Chapter 10, fig:cgal-chebotarev. The running shares of the three factor patterns of x^3 - 2 among the first n
primes, against log n, with the Chebotarev shares 1/6, 1/2 and 1/3 of S_3.

The primes 2 and 3 divide the discriminant -108 and are left out. For p = 2 mod 3 every element of F_p is a cube,
so x^3 - 2 has one root and the pattern is 1+2. For p = 1 mod 3 the cubic has three roots when 2 is a cube, that
is when 2^((p-1)/3) = 1 mod p, and none otherwise, so the pattern is 1+1+1 or 3. Over the first 10000 primes (9998
used) the counts are 1634, 5010 and 3354, as in examples/A5/galoisgroup.
"""

import math

from mhb.figlib import figure


def primes(n):
    ps, m = [], 2
    sieve = bytearray([1]) * 105000
    for m in range(2, len(sieve)):
        if sieve[m]:
            ps.append(m)
            if len(ps) == n:
                return ps
            sieve[m * m::m] = bytearray(len(sieve[m * m::m]))
    raise ValueError(n)


PS = primes(10000)
assert PS[-1] == 104729


def pattern(p):
    if p % 3 == 2:
        return "12"
    return "111" if pow(2, (p - 1) // 3, p) == 1 else "3"


# spot checks against the factorizations by hand: modulo 31, 5 and 7
assert pattern(31) == "111" and pattern(5) == "12" and pattern(7) == "3"
PATS = ["111", "12", "3"]
COUNT = {k: 0 for k in PATS}
RUN = {k: [] for k in PATS}
n = 0
for p in PS:
    if p in (2, 3):
        continue
    COUNT[pattern(p)] += 1
    n += 1
    for k in PATS:
        RUN[k].append((n, COUNT[k] / n))
assert n == 9998 and [COUNT[k] for k in PATS] == [1634, 5010, 3354]
LIMIT = {"111": 1 / 6, "12": 1 / 2, "3": 1 / 3}
SER = {"111": "series1", "12": "series2", "3": "series3"}
NAME = {"111": r"1+1+1", "12": r"1+2", "3": r"3"}

ALT = ("A line chart. The horizontal axis is the number n of primes used, on a logarithmic scale from 10 to 10000. "
       "The vertical axis is a share from 0 to 0.6. Three curves give the share of primes among the first n for "
       "which x cubed minus 2 factors as 1+1+1, as 1+2 and as 3. They wander for small n and then settle near the "
       "dashed lines at 1/6, 1/2 and 1/3, the shares of the identity, the transpositions and the 3-cycles in S_3. "
       "At n = 9998 the shares are 0.163, 0.501 and 0.335.")

YS, XS = 4.0, 2.0  # one unit of share is 4 units of canvas; a factor 10 in n is 2 units


@figure("a5-cgal-chebotarev", size=(5.0, 2.6), alt=ALT)
def cheb(c):
    c.axes(XS, 4 * XS, 0, 0.6 * YS, xlabel="n", ylabel="", xticks=[XS * t for t in (1, 2, 3, 4)],
           xticklabels=["10", "100", "1000", "10000"], yticks=[0, 0.2 * YS, 0.4 * YS, 0.6 * YS],
           yticklabels=["0", "0.2", "0.4", "0.6"], origin=(XS, 0), zero="")
    for k in PATS:
        pts = [(XS * math.log10(m), s * YS) for m, s in RUN[k] if m >= 10 and m % max(1, m // 300) == 0]
        c.curve(pts, color=SER[k], width=0.9)
        c.segment((XS, LIMIT[k] * YS), (4 * XS, LIMIT[k] * YS), color=SER[k], width=0.6, dash="dashed")
        c.label((4 * XS + 0.08, LIMIT[k] * YS), NAME[k], pos="right", size="scriptsize", color=SER[k])
