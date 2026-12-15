"""A3, Chapter 1, fig:grp-triangle-table. The Cayley table of D_3, the six symmetries of an equilateral triangle.

The entry in the row a and the column b is the product ab: first b, then a. Each cell is coloured by its entry, so each
row and each column shows the six colours once. Thick lines cut the table into the rotations e, r, r^2 and the
reflections s, rs, r^2 s; each block holds only rotations or only reflections. The program computes the table from the
permutations of the corners and checks the Latin square property and the pattern of the blocks.
"""

from mhb.figlib import figure, tint

N = 3
R = [(i + 1) % N for i in range(N)]
S = [(-i) % N for i in range(N)]
E = list(range(N))


def mul(p, q):
    return [p[q[i]] for i in range(N)]


def power(p, k):
    out = E
    for _ in range(k):
        out = mul(p, out)
    return out


ELEMS = [power(R, k) for k in range(N)] + [mul(power(R, k), S) for k in range(N)]
NAMES = ["e", "r", "r^2", "s", "rs", "r^2 s"]
IDX = {tuple(p): i for i, p in enumerate(ELEMS)}
assert len(IDX) == 6
TABLE = [[IDX[tuple(mul(a, b))] for b in ELEMS] for a in ELEMS]
for i in range(6):
    assert sorted(TABLE[i]) == list(range(6)) and sorted(TABLE[j][i] for j in range(6)) == list(range(6))
    for j in range(6):
        assert (TABLE[i][j] >= 3) == ((i >= 3) != (j >= 3))   # a rotation exactly when both or neither reflect
assert TABLE[3][1] == 5 and TABLE[1][3] == 4                  # sr = r^2 s, rs = rs: not abelian
COL = [tint("series1", 0.55), tint("series1", 0.75), tint("series1", 0.9),
       tint("series2", 0.55), tint("series2", 0.75), tint("series2", 0.9)]

ALT = ("A six by six table of coloured cells with row and column headings e, r, r squared, s, r s, r squared s. "
       "Rotation entries are in shades of blue and reflection entries in shades of orange. Thick lines split the "
       "table into four three by three blocks: the top left and bottom right blocks hold rotations, the other two "
       "hold reflections.")


@figure("a3-grp-triangle-table", size=(3.4, 3.0), alt=ALT)
def table(c):
    n = 6
    for i in range(n):
        y = n - 1 - i
        c.label((-0.55, y + 0.5), NAMES[i], pos="center", size="footnotesize")
        c.label((i + 0.5, n + 0.45), NAMES[i], pos="center", size="footnotesize")
        for j in range(n):
            v = TABLE[i][j]
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="white", width=0.6,
                   fill=COL[v])
            c.label((j + 0.5, y + 0.5), NAMES[v], pos="center", size="footnotesize")
    c.segment((0, 3), (6, 3), color="ink", width=1.2)
    c.segment((3, 0), (3, 6), color="ink", width=1.2)
    c.path([(0, 0), (6, 0), (6, 6), (0, 6)], closed=True, color="ink", width=0.8)
