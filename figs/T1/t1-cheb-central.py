"""T1, Chapter 10, fig:cheb-central. The prime powers in C(60, 30).

For each prime p <= 60 the bar has height log of p^(v_p), where v_p is the exponent of p in C(60, 30). Every bar is
at most log 60 (dashed). The primes in (30, 60] appear once each, the primes 23 and 29 in (20, 30] do not appear,
and only the primes up to sqrt(60) can appear more than once: here only 2, with 2^4. The program factors C(60, 30)
and checks these facts.
"""

import math

from mhb.figlib import FULL, figure

N = 30
C = math.comb(2 * N, N)
PRIMES = [p for p in range(2, 2 * N + 1) if all(p % d for d in range(2, p))]
V = {}
for p in PRIMES:
    e, x = 0, C
    while x % p == 0:
        x //= p
        e += 1
    V[p] = e
assert all(p ** V[p] <= 2 * N for p in PRIMES)
assert all(V[p] == 1 for p in PRIMES if N < p)
assert all(V[p] == 0 for p in PRIMES if 2 * N / 3 < p <= N) and [p for p in PRIMES if 20 < p <= 30] == [23, 29]
assert [p for p in PRIMES if V[p] > 1] == [2] and V[2] == 4

ALT = ("A bar chart over the primes up to 60. The bar at p has height log of the power of p in C(60, 30). All bars "
       "stay below a dashed line at log 60. The bar at 2 stands for 2 to the 4th. The primes 3, 5 and 13 have no "
       "bar, and neither have 23 and 29, the two primes in the shaded band from 20 to 30; the primes from 31 to 59 "
       "all have bars of height log p.")


@figure("t1-cheb-central", size=(FULL * 0.9, 2.0), aspect="auto", alt=ALT)
def plot(c):
    top = math.log(2 * N)
    c.axes(0, 62, 0, 4.6, xlabel="p", ylabel="", xticks=[10, 20, 30, 40, 50, 60], yticks=[1, 2, 3, 4], over=1.5)
    c.region([(20, 0), (30, 0), (30, 4.4), (20, 4.4)], color="series3", k=0.85)
    c.label((25, 4.4), r"p \nmid \tbinom{60}{30}", pos="above", size="scriptsize", color="series3")
    for p in PRIMES:
        h = V[p] * math.log(p)
        if h:
            c.segment((p, 0), (p, h), color="series1", width=2.2)
        else:
            c.point((p, 0), color="series3", hollow=True, r=1.6)
    c.segment((0, top), (62, top), color="series2", width=0.6, dash="dashed")
    c.label((62, top), r"\log 60", pos="right", size="scriptsize", color="series2")
    c.label((2, 4 * math.log(2)), "2^4", pos="above", size="scriptsize", color="series1")
