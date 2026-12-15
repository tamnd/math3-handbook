"""S20, Chapter 8, fig:dmn-euler (01-dmn-patterns.md).

Fifty unit squares in five rows of ten: the square for n (n = 0..49) is in row n // 10 from the top and column
n % 10, with the number n in it. A square is light if n^2 + n + 41 is prime and dark if not. The primality test is
trial division.
"""
from mhb.figlib import FULL, figure


def prime(m):
    return m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))


BAD = [n for n in range(50) if not prime(n * n + n + 41)]
assert BAD == [40, 41, 44, 49] and 40 * 40 + 40 + 41 == 41 ** 2 and 41 * 41 + 41 + 41 == 41 * 43


@figure("s20-dmn-euler", size=(FULL, 2.3), alt="Fifty squares in five rows of ten, numbered 0 to 49. The squares 0 to 39 are light, because n squared plus n plus 41 is a prime there. In the last row the squares 40, 41, 44 and 49 are dark and the others are light.")
def euler(c):
    for n in range(50):
        x, y = n % 10, -(n // 10)
        c.region([(x, y), (x + 0.9, y), (x + 0.9, y + 0.9), (x, y + 0.9)], color="accent",
                 k=0.3 if n in BAD else 0.88, edge="ink")
        c.label((x + 0.45, y + 0.45), str(n), pos="center", size="footnotesize",
                color="white" if n in BAD else "ink")
    c.region([(10.5, -0.6), (11.0, -0.6), (11.0, -0.1), (10.5, -0.1)], color="accent", k=0.88, edge="ink")
    c.text((11.1, -0.35), "prime", pos="right", size="footnotesize")
    c.region([(10.5, -2.6), (11.0, -2.6), (11.0, -2.1), (10.5, -2.1)], color="accent", k=0.3, edge="ink")
    c.text((11.1, -2.35), "not prime", pos="right", size="footnotesize")
