"""F1, Chapter 9, fig:multiplication-mod-7. The multiplication table of the nonzero classes modulo 7.

Row a and column b hold the remainder of a b on division by 7. The cells are shaded by their value, from light (1)
to dark (6), so a row that holds each value once shows each shade once. Each row is a permutation of 1, ..., 6; this
is the step in the proof of Fermat's little theorem. The row of 3 is framed. The method: the program builds the table
and checks that each row and each column is a permutation.
"""

from mhb.figlib import figure

P = 7
T = [[a * b % P for b in range(1, P)] for a in range(1, P)]
assert all(sorted(row) == list(range(1, P)) for row in T)
assert all(sorted(col) == list(range(1, P)) for col in zip(*T))

ALT = ("A six by six table with rows and columns 1 to 6. The cell in row a and column b holds a times b modulo 7, "
       "shaded by its value. Each row and each column holds 1, 2, 3, 4, 5, 6 once. The row of 3, which reads 3, 6, 2, "
       "5, 1, 4, is framed.")


@figure("f1-multiplication-mod-7", size=(2.5, 2.5), alt=ALT)
def table(c):
    for a in range(1, P):
        c.label((0, -a), str(a), pos="center", size="footnotesize")
        c.label((a, 0), str(a), pos="center", size="footnotesize")
        for b in range(1, P):
            v = T[a - 1][b - 1]
            x, y = b, -a
            k = 8 + 12 * (v - 1)
            c.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)],
                      fill=f"accent!{k}", color="white", width=0.6)
            c.label((x, y), str(v), pos="center", size="footnotesize")
    c.label((0, 0), r"\cdot", pos="center", size="footnotesize")
    c.path([(0.5, 0.5), (0.5, -6.5)], color="ink", width=0.5)
    c.path([(-0.5, -0.5), (6.5, -0.5)], color="ink", width=0.5)
    c.polygon([(0.5, -2.5), (6.5, -2.5), (6.5, -3.5), (0.5, -3.5)], color="ink", width=1.0)
