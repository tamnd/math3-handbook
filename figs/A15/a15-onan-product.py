"""A15, Chapter 10, fig:onan-product. The product action of a 3-cycle on the cube Y^3.

The program checks that sigma = (1 2 3) fixes exactly the three points of the diagonal and has eight cycles of length 3."""

from itertools import product

from mhb.figlib import figure

PTS = list(product(range(3), repeat=3))


def sigma(p):
    """The entry in place 1 goes to place 2, the one in place 2 to place 3, the one in place 3 to place 1."""
    return p[2], p[0], p[1]


assert [p for p in PTS if sigma(p) == p] == [(0, 0, 0), (1, 1, 1), (2, 2, 2)]
assert all(sigma(sigma(sigma(p))) == p for p in PTS)
ORBIT = [(2, 0, 0), (0, 2, 0), (0, 0, 2)]
assert [sigma(p) for p in ORBIT] == ORBIT[1:] + ORBIT[:1]

ALT = ("A cube of three times three times three dots with thin lines. A thick line goes from the dot (0, 0, 0) to the opposite dot "
       "(2, 2, 2) through the dot in the middle of the cube. Three arrows go from (2, 0, 0) to (0, 2, 0), from there to (0, 0, 2) "
       "and back to (2, 0, 0).")


@figure("a15-onan-product", size=(3.2, 2.9), view=(24, 20), target=(1, 1, 1), alt=ALT)
def cube(c):
    for i, j in product(range(3), repeat=2):
        for p, q in (((i, j, 0), (i, j, 2)), ((i, 0, j), (i, 2, j)), ((0, i, j), (2, i, j))):
            c.segment(p, q, color="muted", width=0.4)
    c.segment((0, 0, 0), (2, 2, 2), color="ink", width=2.0)
    for p, q in zip(ORBIT, ORBIT[1:] + ORBIT[:1]):
        a = tuple(u + 0.05 * (v - u) for u, v in zip(p, q))
        b = tuple(u + 0.95 * (v - u) for u, v in zip(p, q))
        c.arrow(a, b, color="accent", width=1.3)
    for p in PTS:
        fixed, hot = sigma(p) == p, p in ORBIT
        c.point(p, r=2.8 if fixed else 2.4 if hot else 1.3, color="accent" if hot else "ink")
    c.label((2, 0, 0), "(2, 0, 0)", pos="below", size="footnotesize")
    c.label((0, 2, 0), "(0, 2, 0)", pos="right", size="footnotesize")
    c.label((0, 0, 2), "(0, 0, 2)", pos="above", size="footnotesize")
    c.label((2, 2, 2), "(2, 2, 2)", pos=-60, size="footnotesize", halo=True)
