"""F1, Chapter 6, fig:relation-grid. The relation "a divides b" on {1, ..., 6} as a table of zeros and ones.

Row a and column b hold 1 when a divides b and 0 otherwise. The ones are in the accent. The diagonal, where every
entry is 1, is shaded: the relation is reflexive. The method: the program computes each entry from the rule b % a == 0
and checks that the table has 14 ones.
"""

from mhb.figlib import figure

A = [1, 2, 3, 4, 5, 6]
M = [[1 if b % a == 0 else 0 for b in A] for a in A]
assert sum(map(sum, M)) == 14 and all(M[i][i] == 1 for i in range(6))

ALT = ("A table with six rows and six columns, both labelled 1 to 6. The entry in row a and column b is 1 when a "
       "divides b and 0 otherwise. The first row is all ones; the diagonal is shaded and holds only ones.")

S = 0.42


@figure("f1-relation-grid", size=(2.9, 2.9), alt=ALT)
def grid(c):
    n = len(A)
    for i in range(n):
        x, y = i * S, -i * S
        c.region([(x - S / 2, y - S / 2), (x + S / 2, y - S / 2), (x + S / 2, y + S / 2), (x - S / 2, y + S / 2)],
                 k=0.85)
    for k in range(n + 1):
        c.segment((-S / 2, S / 2 - k * S), (n * S - S / 2, S / 2 - k * S), color="muted")
        c.segment((-S / 2 + k * S, S / 2), (-S / 2 + k * S, S / 2 - n * S), color="muted")
    for i, a in enumerate(A):
        c.label((-S * 1.05, -i * S), str(a), pos="center")
        c.label((i * S, S * 0.95), str(a), pos="center")
        for j in range(n):
            c.label((j * S, -i * S), str(M[i][j]), pos="center", color="accent" if M[i][j] else "muted")
    c.label((-S * 1.05, S * 0.95), "a \\backslash b", pos="center", size="footnotesize")
