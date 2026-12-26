"""A5, Chapter 3, fig:rcc-polygons. The n from 3 to 100 for which the regular n-gon is constructible.

A grid of ten rows of ten cells holds n = 0, ..., 99 plus 100 in the last place; cells below 3 are left out. A cell
is filled when n = 2^k p_1 ... p_r with distinct Fermat primes, which the program checks agrees with phi(n) being a
power of 2. There are 24 such n.
"""

from mhb.figlib import figure, tint

FERMAT = (3, 5, 17, 257, 65537)


def gauss(n):
    while n % 2 == 0:
        n //= 2
    for p in FERMAT:
        if n % p == 0:
            n //= p
    return n == 1


def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    return r - r // m if m > 1 else r


GOOD = [n for n in range(3, 101) if gauss(n)]
assert GOOD == [n for n in range(3, 101) if phi(n) & (phi(n) - 1) == 0]
assert len(GOOD) == 24
assert GOOD == [3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 24, 30, 32, 34, 40, 48, 51, 60, 64, 68, 80, 85, 96]

ALT = ("A grid of squares numbered 3 to 100 in reading order, in ten rows of ten, of which the top row has only the "
       "last eight. The 24 squares with constructible n are shaded: 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 24, 30, "
       "32, 34, 40, 48, 51, 60, 64, 68, 80, 85 and 96.")


@figure("a5-rcc-polygons", size=(4.2, 3.4), alt=ALT)
def grid(c):
    for n in range(3, 101):
        i = n - 1  # place 100 after 99 by shifting all by one: 3 sits in column 2 of row 0
        row, col = divmod(i, 10)
        x, y = col, -row
        good = n in GOOD
        c.polygon([(x, y), (x + 0.92, y), (x + 0.92, y + 0.92), (x, y + 0.92)],
                  color="accent" if good else "light", width=0.6 if good else 0.4,
                  fill=tint("accent", 0.6) if good else "white")
        c.label((x + 0.46, y + 0.46), str(n), pos="center", size="footnotesize",
                color="ink" if good else "muted")
