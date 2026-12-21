"""A8, Chapter 7, fig:bpq-opening. The numbers 1 to 200 colored by the number of their distinct prime factors.

The program factors each n from 1 to 200 by trial division and counts its distinct primes. It checks that 60 numbers
have one prime, 108 have two and 31 have three or more, and that 60 = 2^2 3 5 and 168 = 2^3 3 7 each have three.
"""

from mhb.figlib import FULL, figure, tint


def primes_of(n):
    out, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            out.add(p)
            n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


KIND = {n: min(len(primes_of(n)), 3) for n in range(1, 201)}
COUNT = {k: sum(1 for v in KIND.values() if v == k) for k in range(4)}
assert COUNT == {0: 1, 1: 60, 2: 108, 3: 31}
assert primes_of(60) == {2, 3, 5} and primes_of(168) == {2, 3, 7}
COLORS = {1: "series1", 2: "series2", 3: "series3"}

ALT = ("A grid of 8 rows of 25 cells holding the numbers 1 to 200, row by row from the top. Each cell is filled with "
       "one of three colors: 60 cells for numbers with one prime factor, 108 for two distinct prime factors, and 31 "
       "for three or more. The cell of 1 is white. The cells of 60 and 168 have a thick outline and a label. A legend "
       "below gives the three colors and counts.")


@figure("a8-bpq-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    s = 0.52
    for n in range(1, 201):
        r, k = divmod(n - 1, 25)
        x, y = k * s, -r * s
        if KIND[n]:
            c.region([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], color=COLORS[KIND[n]], k=0.25)
    for r in range(9):
        c.segment((0, -r * s), (25 * s, -r * s), color="white", width=0.8)
    for k in range(26):
        c.segment((k * s, 0), (k * s, -8 * s), color="white", width=0.8)
    for r in range(8):
        c.label((-0.1, -r * s - s / 2), str(25 * r + 1), pos="left", size="scriptsize", color="muted")
    for n, name in ((60, r"A_5"), (168, r"\mathrm{GL}_3(\mathbb{F}_2)")):
        r, k = divmod(n - 1, 25)
        x, y = k * s, -r * s
        c.polygon([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], color="ink", width=1.4)
        c.label((x + s / 2, y - s / 2), str(n), pos="center", size="tiny", color="white")
        c.label((x + s, y - s / 2), name, pos="right", size="scriptsize", halo=True, gap=3)
    y = -8 * s - 0.45
    for i, (k, words) in enumerate(((1, "one prime"), (2, "two primes"), (3, "three or more"))):
        x = 1.0 + 4.3 * i
        c.region([(x, y + 0.13), (x + 0.3, y + 0.13), (x + 0.3, y - 0.17), (x, y - 0.17)], color=COLORS[k], k=0.25)
        c.text((x + 0.45, y), f"{words} ({COUNT[k]})", pos="right", size="footnotesize")
