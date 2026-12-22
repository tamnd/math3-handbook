"""D5, Chapter 6, fig:cycc-sqrt. The square root bound and the true minimum distance of quadratic residue codes.

The distances come from TestResidue in examples/D5/cyclic, which goes through all codewords. The program computes the bounds.
"""

from math import sqrt

from mhb.figlib import FULL, figure

DISTANCE = {7: 3, 17: 5, 23: 7, 31: 7, 41: 9, 47: 11}


def bound(p):
    d = 1
    while d * d < p or (p % 4 == 3 and d * d - d + 1 < p):
        d += 2
    return d


BOUND = {p: bound(p) for p in DISTANCE}
assert list(BOUND.values()) == [3, 5, 7, 7, 7, 9]
assert all(BOUND[p] <= d for p, d in DISTANCE.items())

ALT = ("A plot over the primes 7, 17, 23, 31, 41 and 47. The true minimum distances are 3, 5, 7, 7, 9 and 11. The bounds, "
       "rounded up to odd numbers, are 3, 5, 7, 7, 7 and 9. They agree for the first four primes. The curve of the square root "
       "of p runs below all points.")


@figure("d5-cycc-sqrt", size=(FULL * 0.85, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 52, 0, 12.5, xlabel="p", ylabel="", xticks=list(DISTANCE), xticklabels=[str(p) for p in DISTANCE],
           yticks=[1, 3, 5, 7, 9, 11], yticklabels=["1", "3", "5", "7", "9", "11"], over=0.04)
    c.curve([(x / 4, sqrt(x / 4)) for x in range(0, 205)], color="muted", width=1.0)
    c.label((51.4, sqrt(51)), r"\sqrt{p}", pos="right", size="footnotesize", color="muted")
    for p, d in DISTANCE.items():
        if d > BOUND[p]:
            c.segment((p, BOUND[p]), (p, d), color="light", width=0.9)
        c.point((p, BOUND[p]), color="ink", r=4.2, hollow=True)
        c.point((p, d), color="accent", r=2.4)
    c.point((3, 11), color="accent", r=2.4)
    c.text((4, 11), "minimum distance", pos="right", size="scriptsize")
    c.point((3, 9.8), color="ink", r=4.2, hollow=True)
    c.text((4, 9.8), "square root bound, rounded up", pos="right", size="scriptsize")
