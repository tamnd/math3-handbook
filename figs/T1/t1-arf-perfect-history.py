"""T1, Chapter 5, fig:arf-perfect-history. The first eight even perfect numbers and their Mersenne primes.

Row k gives the prime p, the Mersenne prime 2^p - 1, the perfect number 2^(p-1)(2^p - 1), and the year the Mersenne
prime was found (from the list of GIMPS): the first four were known in antiquity, 2^13 - 1 appears in an anonymous
manuscript of 1456, 2^17 - 1 and 2^19 - 1 are due to Cataldi in 1588, and 2^31 - 1 to Euler in 1772. The program
checks that each 2^p - 1 is prime, that each number is perfect (for the small ones directly, for all through the
Euclid-Euler formula), and that no other p below 32 gives a prime.
"""

from mhb.figlib import FULL, figure


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


P = [2, 3, 5, 7, 13, 17, 19, 31]
assert [p for p in range(2, 32) if is_prime(2 ** p - 1)] == P
WHEN = ["antiquity"] * 4 + ["1456", "1588 Cataldi", "1588 Cataldi", "1772 Euler"]
PERF = [2 ** (p - 1) * (2 ** p - 1) for p in P]
for q in PERF[:4]:
    assert sum(d for d in range(1, q) if q % d == 0) == q
assert PERF[4] == 33550336 and PERF[7] == 2305843008139952128

ALT = ("A table with eight rows and four columns: p, the Mersenne prime 2 to the p minus 1, the perfect number, and "
       "the year. The rows are p = 2, 3, 5, 7 (known in antiquity) with perfect numbers 6, 28, 496, 8128; p = 13 "
       "(1456) with 33550336; p = 17 and 19 (Cataldi, 1588); and p = 31 (Euler, 1772) with the perfect number "
       "2305843008139952128.")


@figure("t1-arf-perfect-history", size=(FULL, 2.3), alt=ALT, aspect="auto")
def table(c):
    h = 0.27
    xs = [0.0, 0.7, 2.0, 4.6]
    heads = [r"$p$", r"$2^p - 1$", r"perfect number $2^{p-1}(2^p - 1)$", "found"]
    for x, s in zip(xs, heads):
        c.text((x, h), s, pos="right", size="footnotesize", color="series1")
    c.segment((0, h / 2), (5.9, h / 2), color="light", width=0.5)
    for i, p in enumerate(P):
        y = -i * h
        col = "ink" if i < 4 else "series2"
        c.label((xs[0], y), str(p), pos="right", size="footnotesize")
        c.label((xs[1], y), str(2 ** p - 1), pos="right", size="footnotesize")
        c.label((xs[2], y), str(PERF[i]), pos="right", size="footnotesize")
        c.text((xs[3], y), WHEN[i], pos="right", size="footnotesize", color=col)
