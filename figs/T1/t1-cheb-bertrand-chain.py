"""T1, Chapter 10, fig:cheb-bertrand-chain. A chain of primes, each less than twice the one before.

The primes 2, 3, 5, 7, 13, 23, 43, 83, 163, 317, 631 are drawn on a line with a logarithmic scale, where a doubling
is one unit. Each arc joins a prime to the next one, and each arc is shorter than one unit. So for every n with
1 <= n <= 630 some prime of the chain lies in (n, 2n]. The program checks the primes and the ratios.
"""

import math

from mhb.figlib import FULL, figure

CHAIN = [2, 3, 5, 7, 13, 23, 43, 83, 163, 317, 631]
assert all(all(p % d for d in range(2, p)) for p in CHAIN)
assert all(q < 2 * p for p, q in zip(CHAIN, CHAIN[1:]))

ALT = ("A horizontal line with a logarithmic scale, ticks at the powers of 2 from 2 to 1024. Dots mark the primes "
       "2, 3, 5, 7, 13, 23, 43, 83, 163, 317 and 631, and arcs join each to the next. Every arc spans less than "
       "one doubling.")


@figure("t1-cheb-bertrand-chain", size=(FULL, 1.3), aspect="auto", alt=ALT)
def plot(c):
    c.segment((0.7, 0), (10.3, 0), color="ink", width=0.5)
    for k in range(1, 11):
        c.segment((k, -0.08), (k, 0.08), color="muted", width=0.5)
        c.label((k, -0.08), str(2 ** k), pos="below", size="tiny", math=False, color="muted", gap=12)
    xs = [math.log2(p) for p in CHAIN]
    for a, b in zip(xs, xs[1:]):
        m, r = (a + b) / 2, (b - a) / 2
        c.arc((m, 0), r, 0, 180, color="muted", width=0.6)
    for p, x in zip(CHAIN, xs):
        c.point((x, 0), color="accent", r=1.4)
        c.label((x, 0), str(p), pos="below", size="scriptsize", math=False, color="accent", gap=3)
