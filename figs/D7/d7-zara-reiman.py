"""D7, Chapter 3, fig:zara-reiman. The values of z(n, n; 2, 2) for n up to 21 and the bound of Reiman.

The method: the values are the sequence A072567 of the OEIS. The program checks that no value is above the bound
n(1 + sqrt(4n - 3))/2, and that the bound is reached exactly for n = 1, 3, 7, 13, 21, with whole numbers.
"""

import math

from mhb.figlib import FULL, figure

Z = [1, 3, 6, 9, 12, 16, 21, 24, 29, 34, 39, 45, 52, 56, 61, 67, 74, 81, 88, 96, 105]
assert len(Z) == 21


def bound(n):
    return n / 2 * (1 + math.sqrt(4 * n - 3))


RING = []
for n, z in enumerate(Z, 1):
    # z <= bound(n) if and only if (2z - n)^2 <= n^2 (4n - 3), since 2z >= n
    left, right = (2 * z - n) ** 2, n * n * (4 * n - 3)
    assert 2 * z >= n and left <= right
    if left == right:
        RING.append(n)
assert RING == [1, 3, 7, 13, 21]

ALT = ("Dots for the values of z(n, n; 2, 2) from 1 at n = 1 to 105 at n = 21, just below or on a curve that bends "
       "upward. Rings mark the dots at n = 1, 3, 7, 13 and 21, which are on the curve.")


@figure("d7-zara-reiman", size=(FULL, 2.8), aspect="auto", alt=ALT)
def reiman(c):
    c.axes(0, 22, 0, 112, xlabel="n", ylabel="z(n, n; 2, 2)", xticks=[1, 3, 7, 13, 21], yticks=[21, 52, 105])
    c.curve([(1 + 20.5 * i / 200, bound(1 + 20.5 * i / 200)) for i in range(201)], color="series2", width=1.0)
    for n, z in enumerate(Z, 1):
        c.point((n, z), color="ink", r=1.7)
        if n in RING:
            c.point((n, z), color="series1", r=3.6, hollow=True)
            c.point((n, z), color="ink", r=1.7)
    c.label((17.2, bound(17.2)), r"\frac{n}{2}\left(1 + \sqrt{4n - 3}\right)", pos="above left", size="footnotesize",
            color="series2")
