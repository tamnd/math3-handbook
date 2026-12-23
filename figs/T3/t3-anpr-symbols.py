"""T3, Chapter 5, fig:anpr-symbols. The 16 units modulo 60 and the Legendre symbols of -1, 3 and 5 for their primes.

The program computes the symbols by Euler's criterion for every prime p with 5 < p < 20 000 and checks that they depend only on
the class of p modulo 60, that each of the 8 patterns belongs to two classes, that 7 and 43 have the pattern (-1, -1, -1), and
that 1 and 49 have the pattern (1, 1, 1)."""

from math import gcd

from _anpt import primes
from mhb.figlib import FULL, figure

UNITS = [a for a in range(60) if gcd(a, 60) == 1]
PATTERN = {}
for p in primes(20000)[3:]:
    s = tuple(1 if pow(d % p, (p - 1) // 2, p) == 1 else -1 for d in (-1, 3, 5))
    assert PATTERN.setdefault(p % 60, s) == s
assert sorted(PATTERN) == UNITS and len(UNITS) == 16
OF = {s: [a for a in UNITS if PATTERN[a] == s] for s in set(PATTERN.values())}
assert len(OF) == 8 and all(len(v) == 2 for v in OF.values())
assert OF[(-1, -1, -1)] == [7, 43] and OF[(1, 1, 1)] == [1, 49]
print(OF)
ROWS = {d: ", ".join(str(a) for a in UNITS if PATTERN[a][j] == 1) for j, d in enumerate((-1, 3, 5))}
ALT = ("A table of small squares with 16 columns for the units modulo 60 and three rows for the symbols of -1, 3 and 5. A filled "
       f"square means that the symbol is 1. Row -1 is filled at {ROWS[-1]}. Row 3 is filled at {ROWS[3]}. "
       f"Row 5 is filled at {ROWS[5]}. The other squares are empty.")


@figure("t3-anpr-symbols", size=(FULL * 0.95, 1.35), alt=ALT)
def symbols(c):
    h = 0.36
    for j, d in enumerate((-1, 3, 5)):
        c.label((-0.8, -j), str(d), pos="left", size="small")
    for i, a in enumerate(UNITS):
        c.label((i, 0.95), str(a), pos="center", size="small")
        for j, s in enumerate(PATTERN[a]):
            box = [(i - h, -j - h), (i + h, -j - h), (i + h, -j + h), (i - h, -j + h)]
            c.polygon(box, fill="accent" if s == 1 else None, color="accent" if s == 1 else "muted", width=0.7)
