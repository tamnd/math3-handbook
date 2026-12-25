"""P5, Chapter 4, fig:aepr-types. The 91 types of words of length 12 over three letters, as points of a triangle.

The program counts the words in each class. It checks that 51 types have an entropy of at most 1.2 bits, and that their
classes hold 28521 of the 531441 words.
"""

import math

from mhb.figlib import FULL, figure

N, LEVEL = 12, 1.2
CORNERS = ((0.0, 1.0), (-(3**0.5) / 2, -0.5), (3**0.5 / 2, -0.5))   # the letters a, b, c


def entropy(k):
    return -sum(m / N * math.log2(m / N) for m in k if m)


def words(k):
    return math.factorial(N) // math.prod(math.factorial(m) for m in k)


TYPES = [(a, b, N - a - b) for a in range(N + 1) for b in range(N + 1 - a)]
LOW = [k for k in TYPES if entropy(k) <= LEVEL]
assert len(TYPES) == 91 and len(LOW) == 51
assert sum(map(words, TYPES)) == 3**N == 531441 and sum(map(words, LOW)) == 28521
assert min(abs(entropy(k) - LEVEL) for k in TYPES) > 1e-4   # no type is so near to the level that rounding matters


def place(k):
    return tuple(sum(m * v[i] for m, v in zip(k, CORNERS)) / N for i in (0, 1))


ALT = ("A triangle with the letters a, b and c at its corners, and 91 dots in a triangular net with 13 dots on each "
       "edge. All dots on the edges are filled, and so are five dots inside the triangle near each corner. The other "
       "40 dots, around the centre, are hollow.")


@figure("p5-aepr-types", size=(0.8 * FULL, 3.0), alt=ALT)
def types(c):
    c.polygon(list(CORNERS), color="muted", width=0.6)
    for k in TYPES:
        low = k in LOW
        c.point(place(k), color="accent" if low else "ink", hollow=not low, r=2.2)
    for corner, letter, pos in zip(CORNERS, "abc", ("above", "below left", "below right")):
        c.label(corner, letter, pos=pos, gap=5)
