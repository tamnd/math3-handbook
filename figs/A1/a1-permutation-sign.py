"""A1, Chapter 7, fig:permutation-sign. The six permutations of 1, 2, 3 as strings, with their crossings.

The string from i at the top goes straight to sigma(i) at the bottom. Two strings i < j cross exactly when
sigma(i) > sigma(j), an inversion. The method: the program lists the permutations, counts the inversions by pairs,
counts the crossings of the drawn strings by intersecting their pieces, checks that the two counts agree, and
prints the sign under each panel. For 3, 2, 1 the middle string bows, so that its three crossings are apart.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style

PERMS = sorted(itertools.permutations((1, 2, 3)), key=lambda s: (sum(s[i] > s[j] for i in range(3)
                                                                       for j in range(i + 1, 3)), s))


def inversions(s):
    return sum(s[i] > s[j] for i in range(len(s)) for j in range(i + 1, len(s)))


def string(s, i, n: int = 41):
    """The string from (i + 1, 1) at the top to (s[i], 0) at the bottom, as a polyline. It is straight, except that
    for 3, 2, 1 the middle string bows to the right, so that the three crossings are three different points. An odd
    number of pieces keeps the crossings off the joints of the pieces."""
    bow = 0.4 if (s[1] == 2 and s[0] == 3 and i == 1) else 0.0
    return [(i + 1 + t * (s[i] - i - 1) + bow * math.sin(math.pi * t), 1 - t) for t in (k / n for k in range(n + 1))]


def meet(p, q, r, u) -> bool:
    """Do the segments pq and ru cross at a point inside both?"""
    def side(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return side(p, q, r) * side(p, q, u) < 0 and side(r, u, p) * side(r, u, q) < 0


def crossings(s):
    """The points where two drawn strings cross, counted on the polylines."""
    n = 0
    for i, j in itertools.combinations(range(len(s)), 2):
        a, b = string(s, i), string(s, j)
        n += sum(meet(a[k], a[k + 1], b[m], b[m + 1]) for k in range(len(a) - 1) for m in range(len(b) - 1))
    return n


assert len(PERMS) == 6 and all(inversions(s) == crossings(s) for s in PERMS)
assert [inversions(s) for s in PERMS] == [0, 1, 1, 2, 2, 3]
assert sum(inversions(s) % 2 == 0 for s in PERMS) == 3


ALT = ("Six panels of three strings from 1, 2, 3 at the top to 1, 2, 3 at the bottom, labelled 123, +1; 132, minus "
       "1; 213, minus 1; 231, +1; 312, +1; 321, minus 1. They have 0, 1, 1, 2, 2 and 3 crossings; in 321 the middle "
       "string bows.")


@figure("a1-permutation-sign", size=(FULL, 1.25), panels=6, alt=ALT)
def strings(*cs):
    for c, s in zip(cs, PERMS, strict=True):
        c.view(0.4, 3.6, -0.45, 1.45)
        for i in range(3):
            c.path(string(s, i), color="accent", width=style.CURVE)
            c.point((i + 1, 1), color="ink", r=1.5)
            c.point((s[i], 0), color="ink", r=1.5)
            c.label((i + 1, 1), str(i + 1), pos="above", size="small")
            c.label((i + 1, 0), str(i + 1), pos="below", size="small")
        n = inversions(s)
        c.caption = rf"${''.join(map(str, s))}$, ${'+' if n % 2 == 0 else '-'}1$"
