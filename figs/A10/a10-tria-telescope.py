"""A10, Chapter 11, fig:tria-telescope. The telescope of a sequence of complexes.

The program checks for the sequence of multiplications by 2 that 1 - j is injective on the finite sums and that its
cokernel is the colimit: x at the place n and 2x at the place n + 1 have the same value x / 2^n.
"""

from fractions import Fraction
from math import cos, pi, sin

from mhb.figlib import FULL, figure


def one_minus_j(x):
    return [(x[n] if n < len(x) else 0) - (2 * x[n - 1] if n else 0) for n in range(len(x) + 1)]


def value(x):
    return sum(Fraction(a, 2 ** n) for n, a in enumerate(x))


for v in ([1, 0, 0], [0, 3, -1], [5, -2, 7]):
    assert value(one_minus_j(v)) == 0 and any(one_minus_j(v))

ALT = ("Four cylinders side by side with horizontal axes, X_0 to X_3, each a little higher than the one before. The "
       "right end of each cylinder is glued to the left end of the next one, with the labels j_0, j_1 and j_2 at the "
       "joints. A colored arrow goes from the first cylinder to the right through all of them.")
L, RX = 2.5, 0.2
HEIGHT = (0.55, 0.75, 0.95, 1.15)


def half(x, h, a0, a1, n=40):
    return [(x + RX * cos(a), h * sin(a)) for a in (a0 + (a1 - a0) * i / n for i in range(n + 1))]


@figure("a10-tria-telescope", size=(0.95 * FULL, 1.9), alt=ALT)
def telescope(c):
    for n, h in enumerate(HEIGHT):
        x = n * L
        right = half(x + L, h, -pi / 2, pi / 2)
        left = half(x, h, pi / 2, 3 * pi / 2)
        c.region(right + left, color="muted", k=0.9 - 0.04 * n)
        c.segment((x, h), (x + L, h), color="ink", width=0.9)
        c.segment((x, -h), (x + L, -h), color="ink", width=0.9)
        c.path(left, color="ink", width=0.9)
        c.path(half(x, h, -pi / 2, pi / 2), color="ink" if n == 0 else "muted", width=0.9 if n == 0 else 0.6,
               dash="solid" if n == 0 else "dashed")
        c.path(right, color="ink", width=0.9)
        c.label((x + L / 2, h), f"X_{n}", pos="above")
        if n:
            c.label((x, -h), f"j_{n - 1}", pos="below", size="small")
    end = len(HEIGHT) * L
    c.arrow((0.0, 0), (end + 0.9, 0), color="accent", width=1.2)
    c.point((0.0, 0), color="accent", r=2.2)
    c.label((end + 1.0, 0), r"\cdots", pos="right")
