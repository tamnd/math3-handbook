"""S4, Chapter 9, fig:prime-sieve. The sieve of Eratosthenes on a hundred square, finished. The 25 primes up to 100
are tinted, and every other number is crossed out.

Method: primes(100) runs the sieve with the multiples of 2, 3, 5 and 7 and checks the result against a count of
factors; the code checks that there are 25 primes and that the last is 97.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_prime import cross, primes  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import hundred_square, kid  # noqa: E402

P = primes(100)
assert len(P) == 25 and P[-1] == 97
CELL = 0.55


@figure("s4-prime-sieve", size=(WIDE, 3.5), alt="A hundred square with the numbers 1 to 100. The 25 primes are tinted: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89 and 97. All the other numbers are crossed out.")
def sieve(c):
    kid(c, "footnotesize")
    at = hundred_square(c, cell=CELL, marked=P)
    for n in range(1, 101):
        if n not in P:
            cross(c, at[n], CELL)
