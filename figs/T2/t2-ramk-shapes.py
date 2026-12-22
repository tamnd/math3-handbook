"""T2, Chapter 4, fig:ramk-shapes. The running shares of the three shapes of p in Q(2^(1/3)), for 5 <= p <= X <= 10000.

The shape is found from the number of roots of x^3 - 2 modulo p, by Euler's criterion for cubes. The program checks the
counts 200, 616 and 411 at X = 10000, which the table of Section 9 prints, and that the last shares are near 1/6, 1/2, 1/3.
"""

from mhb.figlib import WIDE, figure

N = 10000
sieve = bytearray([1]) * (N + 1)
for q in range(2, 101):
    if sieve[q]:
        sieve[q * q::q] = bytes(len(range(q * q, N + 1, q)))
PRIMES = [p for p in range(5, N + 1) if sieve[p]]


def shape(p):
    """0 for three roots, 1 for one root, 2 for none."""
    if p % 3 == 2:
        return 1
    return 0 if pow(2, (p - 1) // 3, p) == 1 else 2


for p in PRIMES[:40]:
    assert sum((x ** 3 - 2) % p == 0 for x in range(p)) == (3, 1, 0)[shape(p)]
count, SHARES = [0, 0, 0], [[], [], []]
for n, p in enumerate(PRIMES, 1):
    count[shape(p)] += 1
    if p >= 150 and (n % 6 == 0 or p == PRIMES[-1]):
        for k in range(3):
            SHARES[k].append((p, count[k] / n))
assert count == [200, 616, 411] and sum(count) == len(PRIMES) == 1227
LIMIT = [1 / 6, 1 / 2, 1 / 3]
assert all(abs(s[-1][1] - m) < 0.005 for s, m in zip(SHARES, LIMIT))

ALT = ("Three curves for X from 150 to 10000. The share of the primes with norms p and p^2 stays near 1/2, the share of "
       "the inert primes near 1/3 and the share of the primes that split completely near 1/6. All three come closer to "
       "these dashed lines when X grows.")
NAMES = [r"\mathfrak{p}_1\mathfrak{p}_2\mathfrak{p}_3", r"\mathfrak{p}\mathfrak{q}", "(p)"]
FRACTIONS = [r"\frac16", r"\frac12", r"\frac13"]


@figure("t2-ramk-shapes", size=(WIDE * 1.1, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-900, 11500, -0.09, 0.68)
    c.segment((0, 0), (10400, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, 0.65), color="ink", width=0.5)
    for x in range(0, N + 1, 2500):
        c.tick((x, 0), length=3)
        c.label((x, -0.012), str(x), pos="below", size="footnotesize")
    c.label((10400, 0), "X", pos="right", size="footnotesize")
    for k, colour in enumerate(("accent", "ink", "muted")):
        c.segment((0, LIMIT[k]), (10100, LIMIT[k]), color="muted", width=0.5, dash="dashed")
        c.label((-100, LIMIT[k]), FRACTIONS[k], pos="left", size="footnotesize")
        c.curve(SHARES[k], color=colour, width=1.0)
        c.label((10150, LIMIT[k]), NAMES[k], pos="right", size="footnotesize")
