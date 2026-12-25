"""T2, Chapter 10, fig:dzet-density. The share of the primes that split completely, in three Galois extensions of Q.

A prime p splits completely in Q(i) for p = 1 mod 4, in Q(zeta_5) for p = 1 mod 5, and in the splitting field of x^3 - 2
when p = 1 mod 3 and 2 is a cube modulo p. The program checks the counts 4984, 2484 and 1634 for the first 10000 primes.
"""

from mhb.figlib import figure

TOP, LIMIT = 10000, 104729
SIEVE = bytearray([1]) * (LIMIT + 1)
SIEVE[0] = SIEVE[1] = 0
for q in range(2, 324):
    if SIEVE[q]:
        SIEVE[q * q::q] = bytearray(len(range(q * q, LIMIT + 1, q)))
PRIMES = [p for p in range(LIMIT + 1) if SIEVE[p]]
assert len(PRIMES) == TOP and PRIMES[-1] == LIMIT

TESTS = [(lambda p: p % 4 == 1, 1 / 2, r"\mathbb{Q}(i)"), (lambda p: p % 5 == 1, 1 / 4, r"\mathbb{Q}(\zeta_5)"),
         (lambda p: p % 3 == 1 and pow(2, (p - 1) // 3, p) == 1, 1 / 6, "x^3 - 2")]
SHARES, COUNTS = [], []
for test, _, _ in TESTS:
    n, row = 0, []
    for k, p in enumerate(PRIMES, start=1):
        n += test(p)
        if k >= 50 and k % 50 == 0:
            row.append((k, n / k))
    SHARES.append(row)
    COUNTS.append(n)
assert COUNTS == [4984, 2484, 1634]
assert all(abs(v - lim) < 0.02 for row, (_, lim, _) in zip(SHARES, TESTS) for k, v in row if k >= 1000)

ALT = ("Three curves over N from 50 to 10000. They move up and down at the left and then stay close to the dashed lines at "
       "the heights 1/2, 1/4 and 1/6.")


@figure("t2-dzet-density", size=(4.55, 2.6), alt=ALT, aspect="auto")
def plot(c):
    c.axes(0, 10, 0, 6, xlabel="N", ylabel="", xticks=(2, 4, 6, 8, 10), xticklabels=("2000", "4000", "6000", "8000", "10000"),
           yticks=(10 / 6, 10 / 4, 10 / 2), yticklabels=(r"\frac16", r"\frac14", r"\frac12"), over=0.3)
    for i, (row, (_, lim, name)) in enumerate(zip(SHARES, TESTS), start=1):
        c.segment((0, 10 * lim), (10, 10 * lim), color="muted", width=0.6, dash="dashed")
        c.polyline([(k / 1000, 10 * v) for k, v in row], color=f"series{i}", width=0.9)
        c.label((7, 10 * lim), name, pos="above", color=f"series{i}", size="footnotesize", gap=4)
