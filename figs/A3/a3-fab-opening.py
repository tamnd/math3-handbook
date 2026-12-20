"""A3, Chapter 8, fig:fab-opening. The quotient Z^2 / L for the lattice L spanned by (3, 1) and (1, 2).

Each point (x, y) of Z^2 carries the number x + 2y mod 5. This map Z^2 -> Z/5 is onto, it kills (3, 1) and (1, 2), and
its kernel is L, since the index of L is |det| = 5. The points of one class repeat along L. The shaded parallelogram
spanned by (3, 1) and (1, 2), with two of its edges left open, holds exactly one point of each class. The program checks
the kernel, the five points in the parallelogram and their distinct classes.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

U, V = (3, 1), (1, 2)
DET = U[0] * V[1] - U[1] * V[0]
assert DET == 5


def cls(x, y):
    return (x + 2 * y) % 5


assert cls(*U) == 0 and cls(*V) == 0


def coords(x, y):
    """The coordinates (s, t) with (x, y) = s U + t V."""
    s = Fr(x * V[1] - y * V[0], DET)
    t = Fr(U[0] * y - U[1] * x, DET)
    return s, t


INSIDE = [(x, y) for x in range(-1, 6) for y in range(-1, 5) if all(0 <= c < 1 for c in coords(x, y))]
assert len(INSIDE) == DET
assert sorted(cls(x, y) for x, y in INSIDE) == [0, 1, 2, 3, 4]
for x in range(-3, 9):
    for y in range(-3, 9):
        s, t = coords(x, y)
        assert (cls(x, y) == 0) == (s.denominator == 1 and t.denominator == 1)

ALT = ("A square grid of integer points from (-1, -1) to (7, 5), each labelled with a number from 0 to 4, the value of "
       "x + 2y mod 5. The points labelled 0 are large dots and form the lattice L, spanned by the arrows (3, 1) and "
       "(1, 2) from the origin. A shaded parallelogram with corners 0, (3, 1), (4, 3) and (1, 2) holds five points, one "
       "with each label.")


@figure("a3-fab-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    c.region([(0, 0), U, (U[0] + V[0], U[1] + V[1]), V], color="series1", k=0.85, edge="series1", width=0.6)
    for x in range(-1, 8):
        for y in range(-1, 6):
            k = cls(x, y)
            if k == 0:
                c.point((x, y), r=2.4, color="series1")
            else:
                c.point((x, y), r=1.0, color="muted")
            side = "below right" if (x, y) in ((0, 0), U) else "above right"   # clear of the edges going up
            c.label((x, y), str(k), pos=side, size="scriptsize", color="series1" if k == 0 else "ink",
                    gap=1.2)
    c.arrow((0, 0), U, color="series2", width=1.0)
    c.arrow((0, 0), V, color="series2", width=1.0)
