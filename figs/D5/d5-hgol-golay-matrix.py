"""D5, Chapter 3, fig:hgol-golay-matrix. The generator matrix [I | B] of the extended Golay code as a grid of cells.

B has the corner 0, ones in the rest of row 0 and column 0, and a 1 in row i and column j (i, j >= 1) when j - i modulo
11 is 0 or a square, that is, in {0, 1, 3, 4, 5, 9}. The program checks that the rows are orthogonal, that row 0 has
weight 12 and the others weight 8, and that the 4096 words have the weights 0, 8, 12, 16, 24 with the counts 1, 759,
2576, 759, 1.
"""

from collections import Counter

from mhb.figlib import FULL, figure

D = {x * x % 11 for x in range(11)}
assert D == {0, 1, 3, 4, 5, 9}
B = [[int((i == 0) != (j == 0) or (i > 0 and j > 0 and (j - i) % 11 in D)) for j in range(12)] for i in range(12)]
G = [[int(i == j) for j in range(12)] + B[i] for i in range(12)]
assert all(sum(a * b for a, b in zip(r, s)) % 2 == 0 for r in G for s in G)
assert [sum(r) for r in G] == [12] + [8] * 11
WORDS = [0]
for r in G:
    x = int("".join(map(str, r)), 2)
    WORDS += [w ^ x for w in WORDS]
assert Counter(bin(w).count("1") for w in WORDS) == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}

ALT = ("A grid of 12 rows and 24 columns, numbered 0 to 11 in each half. The left half has dark cells on its diagonal. "
       "In the right half the corner is white, and the rest of the first row and of the first column is dark and "
       "tinted as a border. The other 11 by 11 cells repeat the pattern of 1s at 0, 1, 3, 4, 5, 9, shifted by one "
       "step to the right in each row.")


@figure("d5-hgol-golay-matrix", size=(FULL, 2.9), alt=ALT)
def matrix(c):
    for i, r in enumerate(G):
        c.label((-0.3, 0.5 - i), str(i), pos="left", size="scriptsize", color="muted")
        for j, b in enumerate(r):
            x = j + (0.5 if j >= 12 else 0)
            border = j >= 12 and (i == 0) != (j == 12)
            c.polygon([(x, -i), (x + 1, -i), (x + 1, 1 - i), (x, 1 - i)], color="light", width=0.4,
                      fill=("accent" if border else "ink") if b else "white")
    for j in range(24):
        c.label((j + 0.5 + (0.5 if j >= 12 else 0), 1.1), str(j % 12), pos="above", size="scriptsize", color="muted")
    for x in (0, 12.5):
        c.polygon([(x, -11), (x + 12, -11), (x + 12, 1), (x, 1)], color="ink", width=0.8)
    c.label((6, -11.2), "I_{12}", pos="below", size="footnotesize")
    c.label((18.5, -11.2), "B", pos="below", size="footnotesize")
