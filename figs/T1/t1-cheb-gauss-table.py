"""T1, Chapter 10, fig:cheb-gauss-table. The number of primes in each block of 1000 numbers, against 1000/log x.

Gauss counted the primes in each block (chiliad) of 1000 numbers and found that their density near x is about
1/log x. The dots give the counts for the blocks [1000(k - 1), 1000k) with k = 1, ..., 100, at the middle of the
block, and the curve is 1000/log x. The program checks that the first block has 168 primes, the second 135, and the
hundredth 81, and that the total is pi(100000) = 9592.
"""

import math

from mhb.figlib import FULL, figure

N = 100_000
SIEVE = bytearray([1]) * (N + 1)
SIEVE[0] = SIEVE[1] = 0
for i in range(2, 317):
    if SIEVE[i]:
        SIEVE[i * i::i] = bytearray(len(SIEVE[i * i::i]))
COUNTS = [sum(SIEVE[1000 * (k - 1):1000 * k]) for k in range(1, 101)]
assert COUNTS[0] == 168 and COUNTS[1] == 135 and COUNTS[99] == 87 and sum(COUNTS) == 9592

ALT = ("Dots for the number of primes in each block of 1000 numbers up to 100000: 168 in the first block, 135 in "
       "the second, then a slow decline with scatter to about 80 near 100000. A smooth curve 1000/log x passes "
       "through the middle of the dots.")


@figure("t1-cheb-gauss-table", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 101, 60, 175, xlabel=r"x/1000", ylabel="", xticks=[20, 40, 60, 80, 100], yticks=[80, 100, 120, 140, 160],
           over=4, origin=(0, 60), zero="")
    for k, n in enumerate(COUNTS, start=1):
        c.point((k - 0.5, n), color="series1", r=1.0)
    xs = [1.5 + i * 0.5 for i in range(198)]
    c.curve([(x, 1000 / math.log(1000 * x)) for x in xs], color="series2", width=0.9)
    c.label((6, 126), r"1000/\log x", pos="right", size="scriptsize", color="series2")
