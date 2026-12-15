"""T1, Chapter 11, fig:prt-pseudoprimes. The pseudoprimes to the base 2 against the primes, up to 10^6.

The program sieves the primes up to 10^6 and finds the odd composite n with 2^(n-1) ≡ 1 (mod n), the pseudoprimes
to the base 2, and among them the Carmichael numbers by Korselt's criterion. It checks the counts: 78498 primes, 245
pseudoprimes to the base 2 and 43 Carmichael numbers below 10^6, and 22 pseudoprimes below 10^4, the first 341. The
plot shows log10 of the three counts against log10 x.
"""

import math

from mhb.figlib import FULL, figure

N = 10 ** 6
SIEVE = bytearray([1]) * (N + 1)
SIEVE[0] = SIEVE[1] = 0
for i in range(2, 1001):
    if SIEVE[i]:
        SIEVE[i * i::i] = bytearray(len(SIEVE[i * i::i]))
PRIMES = [p for p in range(N + 1) if SIEVE[p]]
PSP = [n for n in range(3, N, 2) if not SIEVE[n] and pow(2, n - 1, n) == 1]


def korselt(n):
    m, ps = n, []
    for p in PRIMES:
        if p * p > m:
            break
        if m % p == 0:
            m //= p
            if m % p == 0:
                return False
            ps.append(p)
    if m > 1:
        ps.append(m)
    return len(ps) >= 2 and all((n - 1) % (p - 1) == 0 for p in ps)


CARM = [n for n in range(3, N, 2) if not SIEVE[n] and korselt(n)]
assert (len(PRIMES), len(PSP), len(CARM)) == (78498, 245, 43)
assert PSP[0] == 341 and len([n for n in PSP if n < 10 ** 4]) == 22 and CARM[0] == 561
assert set(CARM) <= set(PSP)

ALT = ("Three staircases on log-log axes, for x from 10 to 10^6. The count of primes rises to 78498. Far below it, "
       "the count of pseudoprimes to the base 2 starts at 341 and reaches 245, and just below that the count of "
       "Carmichael numbers starts at 561 and reaches 43.")


def stairs(xs, x0=1):
    """The staircase of the count of the xs up to x, from log10 x = x0 to 6, thinned for large x."""
    pts, last = [], None
    for k, x in enumerate(xs, 1):
        lx = math.log10(x)
        if lx < x0 or (last is not None and lx - last < 0.004 and k < len(xs)):
            continue
        if pts:
            pts.append((lx, pts[-1][1]))
        else:
            pts.append((max(x0, lx), math.log10(k - 1) if k > 1 else 0))
        pts.append((lx, math.log10(k)))
        last = lx
    pts.append((6, math.log10(len(xs))))
    return pts


@figure("t1-prt-pseudoprimes", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.axes(1, 6.05, 0, 5, xlabel=r"\log_{10} x", ylabel=r"\log_{10} \text{count}", xticks=[1, 2, 3, 4, 5, 6],
           yticks=[1, 2, 3, 4, 5], origin=(1, 0), zero="", over=0.15)
    c.path(stairs(PRIMES), color="ink", width=0.7)
    c.path(stairs(PSP), color="series1", width=0.8)
    c.path(stairs(CARM), color="series2", width=0.8)
    c.label((6, math.log10(78498)), r"\text{primes}, 78498", pos="right", size="scriptsize")
    c.label((6, math.log10(245)), r"\text{base-2 pseudoprimes}, 245", pos="right", size="scriptsize",
            color="series1")
    c.label((6, math.log10(43)), r"\text{Carmichael}, 43", pos="right", size="scriptsize", color="series2")
