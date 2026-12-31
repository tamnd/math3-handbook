"""G27, Chapter 1, fig:pean-opening. The first three polygons of Peano's curve.

The program reads the squares of side 3^-n from the formula of Section 1.1: for a ternary word t_1 ... t_2n it sets
a_j = k^(t_2 + t_4 + ... + t_(2j-2))(t_(2j-1)) and b_j = k^(t_1 + t_3 + ... + t_(2j-1))(t_(2j)), with k(d) = 2 - d,
and takes the square with lower left corner (0.a_1...a_n, 0.b_1...b_n) in base 3. It checks that the words in their
order give each square once, that consecutive squares share an edge, that the first square is at the lower left
corner and the last one at the upper right corner, and the order for n = 1 that the text and the program `curves` give.
"""

import itertools

from mhb.figlib import FULL, figure


def k_pow(m, d):
    return d if m % 2 == 0 else 2 - d


def peano_squares(n):
    out = []
    for t in itertools.product(range(3), repeat=2 * n):
        i = j = 0
        for q in range(1, n + 1):
            a = k_pow(sum(t[1:2 * q - 2:2]), t[2 * q - 2])
            b = k_pow(sum(t[0:2 * q - 1:2]), t[2 * q - 1])
            i, j = 3 * i + a, 3 * j + b
        out.append((i, j))
    return out


SQ = {n: peano_squares(n) for n in (1, 2, 3)}
assert SQ[1] == [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2)]
for n, s in SQ.items():
    assert len(set(s)) == 9 ** n
    assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1 for p, q in zip(s, s[1:]))
    assert s[0] == (0, 0) and s[-1] == (3 ** n - 1, 3 ** n - 1)

ALT = ("Three unit squares side by side. In each a grey grid, of 3 by 3 squares in the first and of 9 by 9 "
       "squares in the other two, and a polygon that joins the centres of the squares of side 1/3, 1/9 and 1/27. The polygon starts at the lower left corner, runs up, down and up "
       "again in columns, and ends at the upper right corner, with a finer pattern of the same kind at each step.")


@figure("g27-pean-opening", size=(FULL * 0.95, 1.65), panels=3, alt=ALT)
def plot(*panels):
    for n, c in zip((1, 2, 3), panels):
        m = 3 ** n
        h = 1 / m
        if n < 3:
            c.grid(0, 1, 0, 1, step=h, color="light")
        else:
            c.grid(0, 1, 0, 1, step=1 / 9, color="light")
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.5)
        pts = [((i + 0.5) * h, (j + 0.5) * h) for i, j in SQ[n]]
        c.curve(pts, width=1.0 if n < 3 else 0.7)
        c.label((0.5, -0.02), f"n = {n}", pos="below", size="footnotesize")
        c.view(-0.04, 1.04, -0.2, 1.04)
