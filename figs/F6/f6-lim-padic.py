"""F6, Chapter 5, fig:lim-padic. The tower Z/8 → Z/4 → Z/2 and a compatible family.

Three columns of dots: the eight residues mod 8, the four mod 4 and the two mod 2, with a line from each residue to
its remainder in the next column. A compatible family picks one residue in each column, joined by lines: the accent
family is (7, 3, 1), the image of -1, whose binary digits are all 1. The program checks that the reductions compose,
that the tower has exactly 8 compatible families, one for each residue mod 8, and that the family of -1 is (7, 3, 1).
For the tower up to Z/2^10 it checks that the family of -1 is (2^n - 1)_n, with all binary digits 1.
"""

from mhb.figlib import FULL, figure

N = (8, 4, 2)


def red(x, m):
    return x % m


assert all(red(red(x, 4), 2) == red(x, 2) for x in range(8))
families = [(a, b, c) for a in range(8) for b in range(4) for c in range(2) if red(a, 4) == b and red(b, 2) == c]
assert len(families) == 8 and sorted(f[0] for f in families) == list(range(8))
minus_one = tuple((-1) % m for m in N)
assert minus_one == (7, 3, 1) and minus_one in families
assert all(((-1) % 2 ** n) == 2 ** n - 1 and bin(2 ** n - 1)[2:] == "1" * n for n in range(1, 11))

ALT = ("Three columns of dots labelled Z mod 8, Z mod 4 and Z mod 2, with 8, 4 and 2 dots numbered from 0. Thin "
       "lines join each residue to its remainder in the next column. The path 7, 3, 1 is in the accent colour.")


@figure("f6-lim-padic", size=(FULL, 2.2), alt=ALT)
def padic(c):
    xs = (0.0, 1.8, 3.6)

    def at(col, v):
        return (xs[col], 0.32 * (v - (N[col] - 1) / 2))
    for col in range(2):
        for v in range(N[col]):
            w = red(v, N[col + 1])
            on = minus_one[col] == v
            c.segment(at(col, v), at(col + 1, w), color="accent" if on else "light",
                      width=1.1 if on else 0.5)
    for col, m in enumerate(N):
        for v in range(m):
            on = minus_one[col] == v
            c.point(at(col, v), color="accent" if on else "ink", r=2.2 if on else 1.6)
            c.label(at(col, v), str(v), pos=("left", "above", "right")[col], size="scriptsize")
        c.label((xs[col], 1.45), rf"\mathbb{{Z}}/{m}\mathbb{{Z}}", pos="center", size="small")
