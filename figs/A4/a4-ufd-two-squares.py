"""A4, Chapter 4, fig:ufd-two-squares. The primes p < 100 that are sums of two squares, as Pythagoras squares.

Each prime p = 2 or p = 1 (mod 4) below 100 is a^2 + b^2 with a >= b >= 1, in exactly one way. The figure draws the right
triangle with legs a and b and the square on its hypotenuse, which has area p. All shapes share one scale. The program
finds each pair by search, checks that it is unique, and checks that the square on the hypotenuse has area p.
"""

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(2, 100) if all(p % k for k in range(2, p)) and (p == 2 or p % 4 == 1)]
assert PRIMES == [2, 5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]


def pairs(p):
    return [(a, b) for a in range(1, p) for b in range(1, a + 1) if a * a + b * b == p]


AB = {}
for p in PRIMES:
    (a, b), = pairs(p)
    AB[p] = (a, b)
    # the square on the hypotenuse from (a, 0) to (0, b): its side vector is (-a, b), of squared length p
    assert a * a + b * b == p

ROWS = [PRIMES[:7], PRIMES[7:]]

ALT = ("Twelve small drawings in two rows, all at one scale, for the primes 2, 5, 13, 17, 29, 37, 41 in the top row "
       "and 53, 61, 73, 89, 97 in the bottom row. Each drawing is a right triangle with legs a and b and a tilted "
       "square on its hypotenuse. Under each drawing is the equation p = a squared plus b squared, for example 97 = "
       "9 squared plus 4 squared.")


def shape(c, x, y, a, b):
    tri = [(x, y), (x + a, y), (x, y + b)]
    sq = [(x + a, y), (x + a + b, y + a), (x + b, y + a + b), (x, y + b)]
    c.region(sq, color="accent", edge="accent", width=0.6)
    c.polygon(tri, color="ink", width=0.6)


@figure("a4-ufd-two-squares", size=(FULL, 2.7), alt=ALT)
def two_squares(c):
    y = 16.0
    for row in ROWS:
        x = 0.0
        for p in row:
            a, b = AB[p]
            w = max(a + b, 7.0)
            x0 = x + (w - (a + b)) / 2
            shape(c, x0, y, a, b)
            c.label((x + w / 2, y - 0.5), rf"{p} = {a}^2 + {b}^2", pos="below", size="scriptsize")
            x += w + 1.2
        y -= 16.5
