"""N8, Chapter 9, fig:fagr-product. The characters of Z/2Z x Z/4Z as a table of colours.

The character with the pair (k, l) takes the value (-1)^(kx) i^(ly) at the element (x, y). The rows of the table are
the eight characters, the columns the eight elements, and each cell has the colour and the letter of its value: 1, i,
-1 or -i. The program checks that every row is a homomorphism, that the rows are distinct, and that every row but the
first has the sum 0 and every two rows are orthogonal.
"""

from mhb.figlib import FULL, figure

G = [(x, y) for x in range(2) for y in range(4)]
POWER = [[(2 * k * x + m * y) % 4 for (x, y) in G] for (k, m) in G]
T = [[1j ** e for e in row] for row in POWER]
for row in T:
    for a, (x, y) in enumerate(G):
        for b, (u, v) in enumerate(G):
            assert abs(row[G.index(((x + u) % 2, (y + v) % 4))] - row[a] * row[b]) < 1e-12
assert len({tuple(r) for r in POWER}) == 8
for a in range(8):
    for b in range(8):
        s = sum(T[a][j].conjugate() * T[b][j] for j in range(8))
        assert abs(s - (8 if a == b else 0)) < 1e-12

TEXT = ["1", "i", "-1", "-i"]
FILL = [("white", None), ("series1", 0.6), ("series2", 0.35), ("series3", 0.65)]

ALT = ("A table with eight rows and eight columns. The rows are the characters with the pairs (0,0) to (1,3), the "
       "columns the elements (0,0) to (1,3). Each cell has one of the values 1, i, -1 and -i, with one colour for "
       "each. The first row is 1 everywhere. The left half and the right half of a row agree when the first number of "
       "the pair is 0 and are opposite when it is 1.")


@figure("n8-fagr-product", size=(FULL * 0.95, 2.6), aspect="auto", alt=ALT)
def product(c):
    for r in range(8):
        for s in range(8):
            e = POWER[r][s]
            box = [(s, -r), (s + 1, -r), (s + 1, -r - 1), (s, -r - 1)]
            name, k = FILL[e]
            if k is None:
                c.polygon(box, color="muted", width=0.4)
            else:
                c.region(box, color=name, k=k, edge="muted", width=0.4)
            c.label((s + 0.5, -r - 0.5), TEXT[e], pos="center", size="scriptsize")
        c.label((-0.55, -r - 0.5), "(%d, %d)" % G[r], pos="center", size="scriptsize")
        c.label((r + 0.5, 0.45), "(%d, %d)" % G[r], pos="center", size="scriptsize")
    c.segment((4, 0.1), (4, -8.1), color="ink", width=1.0)
    c.segment((-0.1, -4), (8.1, -4), color="ink", width=1.0)
    c.label((-0.55, 0.45), r"(k, l) \backslash (x, y)", pos="left", size="scriptsize", gap=0)
