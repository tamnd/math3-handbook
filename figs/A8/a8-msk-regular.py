"""A8, Chapter 2, fig:msk-regular. The group algebra C[S_3] as block matrices, C x C x M_2(C).

Each element a of C[S_3] goes to the block diagonal matrix with the blocks triv(a), sign(a) and rho(a), where rho is
the plane of the triangle with the integer matrices of Chapter 1. The program checks that this is a homomorphism on
the group, and that the 6 x 6 matrix whose columns are the six entries of the blocks of the six group elements has
rank 6, so that the map from C[S_3] to C x C x M_2(C) is a bijection, and 6 = 1 + 1 + 4.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


I = [[1, 0], [0, 1]]
R = [[0, -1], [1, -1]]
S = [[0, 1], [1, 0]]
G = [I, R, mul(R, R), S, mul(S, R), mul(R, S)]
SGN = [1, 1, 1, -1, -1, -1]
for i, g in enumerate(G):
    for j, h in enumerate(G):
        k = G.index(mul(g, h))
        assert SGN[k] == SGN[i] * SGN[j]


def block(i):
    return [1, SGN[i], G[i][0][0], G[i][0][1], G[i][1][0], G[i][1][1]]


def rank(rows):
    m = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    for col in range(len(m[0])):
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][col] != 0:
                f = m[i][col] / m[rk][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


assert rank([block(i) for i in range(6)]) == 6 == 1 + 1 + 4

ALT = ("Three 4 by 4 grids. Each has a 1 by 1 block, another 1 by 1 block and a 2 by 2 block on the diagonal, and zeros "
       "elsewhere. The first grid is the image of r, with entries 1, 1 and the matrix with rows 0 -1 and 1 -1. The second "
       "is the image of s 3, with entries 1, -1 and the matrix with rows 0 1 and 1 0. The third shows a general element, "
       "with blocks labeled C, C and M 2 of C, and the count 6 = 1 + 1 + 4.")

CELLS = [(0, 0), (1, 1), (2, 2), (2, 3), (3, 2), (3, 3)]
COLS = ["series1", "series2", "series3"]


def grid(c, x0, h, entries, title):
    for r in range(4):
        for s in range(4):
            x, y = x0 + s * h, -r * h
            if (r, s) in CELLS:
                col = COLS[min(r, 2)]
                c.polygon([(x, y), (x + h, y), (x + h, y - h), (x, y - h)], fill=f"{col}!30", color=None)
            elif entries is not None:
                c.label((x + h / 2, y - h / 2), "0", pos="center", color="muted", size="scriptsize")
    for r in range(5):
        c.segment((x0, -r * h), (x0 + 4 * h, -r * h), color="light", width=0.4)
        c.segment((x0 + r * h, 0), (x0 + r * h, -4 * h), color="light", width=0.4)
    if entries is not None:
        for (r, s), v in zip(CELLS, entries):
            c.label((x0 + (s + 0.5) * h, -(r + 0.5) * h), str(v), pos="center", size="footnotesize")
    c.label((x0 + 2 * h, 0.4), title, pos="center", size="footnotesize")


@figure("a8-msk-regular", size=(FULL, 1.6), alt=ALT)
def regular(c):
    h = 0.6
    grid(c, 0, h, block(1), r"r")
    grid(c, 3.4, h, block(3), r"s_3")
    x0 = 6.8
    grid(c, x0, h, None, r"a \in \mathbb{C}[S_3]")
    c.label((x0 + 0.5 * h, -0.5 * h), r"\mathbb{C}", pos="center", size="scriptsize")
    c.label((x0 + 1.5 * h, -1.5 * h), r"\mathbb{C}", pos="center", size="scriptsize")
    c.label((x0 + 3 * h, -3 * h), r"M_2(\mathbb{C})", pos="center", size="scriptsize")
    c.label((x0 + 4 * h + 0.4, -1.2), r"6 = 1 + 1 + 4", pos="right", size="footnotesize")
