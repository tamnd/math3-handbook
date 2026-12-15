"""F1, Chapter 9, fig:sieve-100. The sieve of Eratosthenes on the numbers 1 to 100.

The numbers stand in ten rows of ten. Each composite number carries a small mark in the colour of its least prime
factor: 2, 3, 5 or 7. The primes are in the accent and have no mark. No composite number up to 100 needs a factor
larger than 7, since 11 squared is 121. The method: the program runs the sieve, and checks the 25 primes against a
test by trial division.
"""

from mhb.figlib import figure

N = 100
crossed = {}
for p in range(2, N + 1):
    if p in crossed:
        continue
    for m in range(p * p, N + 1, p):
        crossed.setdefault(m, p)
PRIMES = [n for n in range(2, N + 1) if n not in crossed]
assert PRIMES == [n for n in range(2, N + 1) if all(n % d for d in range(2, n))]
assert len(PRIMES) == 25 and set(crossed.values()) == {2, 3, 5, 7}

SHADE = {2: "muted", 3: "muted", 5: "muted", 7: "muted"}
MARK = {2: [(-0.38, -0.38), (0.38, 0.38)], 3: [(-0.38, 0.38), (0.38, -0.38)],
        5: [(-0.4, 0.0), (0.4, 0.0)], 7: [(0.0, -0.4), (0.0, 0.4)]}

ALT = ("A ten by ten grid of the numbers 1 to 100. The 25 primes 2, 3, 5, 7, 11, ..., 97 are in colour. Each other "
       "number from 4 on has one grey stroke: a rising diagonal for the multiples of 2, a falling diagonal for the "
       "other multiples of 3, a horizontal stroke for the other multiples of 5, and a vertical stroke for 49, 77 "
       "and 91, the other multiples of 7.")


def cell(n):
    i = (n - 1) // 10
    j = (n - 1) % 10
    return (j, -i)


@figure("f1-sieve-100", size=(3.4, 3.4), alt=ALT)
def sieve(c):
    for k in range(11):
        c.path([(-0.5, 0.5 - k), (9.5, 0.5 - k)], color="light", width=0.4)
        c.path([(k - 0.5, 0.5), (k - 0.5, -9.5)], color="light", width=0.4)
    for n in range(1, N + 1):
        x, y = cell(n)
        if n in PRIMES:
            c.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)],
                      fill="accent!18", color=None)
            c.label((x, y), str(n), pos="center", color="accent", size="scriptsize")
        else:
            if n in crossed:
                (u0, v0), (u1, v1) = MARK[crossed[n]]
                c.path([(x + u0, y + v0), (x + u1, y + v1)], color="muted", width=0.5)
            c.label((x, y), str(n), pos="center", color="muted" if n > 1 else "ink", size="scriptsize")
