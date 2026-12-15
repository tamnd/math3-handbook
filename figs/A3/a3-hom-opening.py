"""A3, Chapter 3, fig:hom-opening. The table of D_4 sorted by the cosets of its center.

The eight symmetries of the square are permutations of the four places, with r = (1 2 3 4) and s = (2 4) as in
Chapter 1, composed from right to left. The center Z = {e, r^2} has four cosets. The rows and the columns are sorted by
coset, and each cell is coloured by the coset of its entry. The program checks that each 2 by 2 block holds one colour,
so that the blocks multiply like the cosets, and that the table of the cosets is the table of V_4.
"""

from mhb.figlib import FULL, figure, tint

N = 4
E = tuple(range(N))
R = tuple((i + 1) % N for i in range(N))
S = tuple((-i) % N for i in range(N))


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))        # first q, then p


def power(p, k):
    out = E
    for _ in range(k):
        out = mul(p, out)
    return out


r = [power(R, k) for k in range(N)]
ELEMS = [r[0], r[2], r[1], r[3], S, mul(r[2], S), mul(r[1], S), mul(r[3], S)]
NAMES = ["e", "r^2", "r", "r^3", "s", "r^2 s", "rs", "r^3 s"]
assert len(set(ELEMS)) == 8
CENTER = [g for g in ELEMS if all(mul(g, h) == mul(h, g) for h in ELEMS)]
assert CENTER == [r[0], r[2]]
COSET = {g: i // 2 for i, g in enumerate(ELEMS)}
for i in range(4):
    assert {mul(ELEMS[2 * i], z) for z in CENTER} == {ELEMS[2 * i], ELEMS[2 * i + 1]}
TABLE = [[COSET[mul(a, b)] for b in ELEMS] for a in ELEMS]
Q = [[TABLE[2 * i][2 * j] for j in range(4)] for i in range(4)]
for i in range(8):
    for j in range(8):
        assert TABLE[i][j] == Q[i // 2][j // 2]          # one colour in each block
assert all(Q[i][i] == 0 for i in range(4)) and all(Q[i][j] == Q[j][i] for i in range(4) for j in range(4))
COL = [tint("series1", 0.8), tint("series2", 0.7), tint("series3", 0.7), tint("series4", 0.7)]
QNAMES = ["Z", "rZ", "sZ", "rsZ"]

ALT = ("Left: the eight by eight table of the symmetries of a square, with rows and columns in the order e, r squared, "
       "r, r cubed, s, r squared s, r s, r cubed s. Each cell is coloured by one of four colours, and thick lines cut "
       "the table into two by two blocks, each of one colour. Right: the four by four table of the cosets Z, r Z, s Z, "
       "r s Z in the same colours, with Z on the diagonal.")


def grid(c, n, names, entry, block):
    for i in range(n):
        y = n - 1 - i
        c.label((-0.6, y + 0.5), names[i], pos="center", size="scriptsize")
        c.label((i + 0.5, n + 0.45), names[i], pos="center", size="scriptsize")
        for j in range(n):
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="white", width=0.6,
                   fill=COL[entry(i, j)])
    for k in range(block, n, block):
        c.segment((0, k), (n, k), color="ink", width=1.1)
        c.segment((k, 0), (k, n), color="ink", width=1.1)
    c.path([(0, 0), (n, 0), (n, n), (0, n)], closed=True, color="ink", width=0.8)


@figure("a3-hom-opening", size=(FULL, 2.9), panels=2, alt=ALT)
def opening(a, b):
    grid(a, 8, NAMES, lambda i, j: TABLE[i][j], 2)
    a.caption = r"$D_4$, sorted by the cosets of $Z = \{e, r^2\}$"
    grid(b, 4, QNAMES, lambda i, j: Q[i][j], 4)
    for i in range(4):
        for j in range(4):
            b.label((j + 0.5, 3 - i + 0.5), QNAMES[Q[i][j]], pos="center", size="scriptsize")
    b.caption = r"the table of $D_4/Z$"
