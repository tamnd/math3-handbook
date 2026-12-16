"""D12, Chapter 8, fig:dyp-matrix-chain. The cost table and the tree of the best order for six matrices.

The matrices A_1, ..., A_6 have the sizes d_0 x d_1, ..., d_5 x d_6 with d = (20, 5, 40, 10, 30, 5, 15). The
program fills the table m[i][j] of alg:dyp-matrix-chain by the length of the chain, with the split s[i][j] (the
first best k). It checks that m[1][6] = 5625, that the order is (A1(((A2A3)(A4A5))A6)), that the product from left
to right costs 22500 and the worst order 51250. On the left the table, with the cells of the best tree in the accent
colour; on the right the tree of the best order, each inner node with its cost.
"""

from mhb.figlib import FULL, figure, style, tint

D = [20, 5, 40, 10, 30, 5, 15]
N = len(D) - 1
M = [[0] * (N + 1) for _ in range(N + 1)]
S = [[0] * (N + 1) for _ in range(N + 1)]
W = [[0] * (N + 1) for _ in range(N + 1)]
for length in range(2, N + 1):
    for i in range(1, N - length + 2):
        j = i + length - 1
        M[i][j] = None
        for k in range(i, j):
            q = M[i][k] + M[k + 1][j] + D[i - 1] * D[k] * D[j]
            if M[i][j] is None or q < M[i][j]:
                M[i][j], S[i][j] = q, k
        W[i][j] = max(W[i][k] + W[k + 1][j] + D[i - 1] * D[k] * D[j] for k in range(i, j))


def paren(i, j):
    return f"A{i}" if i == j else "(" + paren(i, S[i][j]) + paren(S[i][j] + 1, j) + ")"


def cells(i, j):
    return [] if i == j else [(i, j)] + cells(i, S[i][j]) + cells(S[i][j] + 1, j)


TREE = cells(1, N)
assert M[1][N] == 5625 and paren(1, N) == "(A1(((A2A3)(A4A5))A6))" and W[1][N] == 51250
assert sum(D[0] * D[k] * D[k + 1] for k in range(1, N)) == 22500

ALT = ("Two panels. Left: an upper triangular table with rows i = 1 to 6 and columns j = 1 to 6; the cell (i, j) holds "
       "the least cost of the product of A_i to A_j. The first row reads " +
       ", ".join(str(M[1][j]) for j in range(1, N + 1)) + ". The cells " +
       ", ".join(f"({i}, {j})" for i, j in TREE) + " of the best tree are in the accent colour. Right: the tree of "
       "the order A1 times the product of A2 A3, A4 A5 and A6, with the leaves A1 to A6 and the cost of each inner "
       "node.")

C = 0.62


def leaf_x(k):
    return (k - 1) * 0.62


def draw_tree(c, i, j, y):
    if i == j:
        x = leaf_x(i)
        c.circle((x, y), 0.2, color="ink", width=style.CTRL, fill="white")
        c.label((x, y), f"A_{i}", pos="center", size="scriptsize")
        c.label((x, y - 0.22), f"{D[i - 1]}\\times{D[i]}", pos="below", size="tiny", color="muted")
        return x
    k = S[i][j]
    xl = draw_tree(c, i, k, y - 0.55 if i < k else y - 0.55)
    xr = draw_tree(c, k + 1, j, y - 0.55)
    x = (xl + xr) / 2
    for xc in (xl, xr):
        c.segment((x, y - 0.14), (xc, y - 0.41), color="muted", width=style.CTRL)
    c.circle((x, y), 0.14, color="accent", width=style.CTRL, fill=tint("accent", 0.6))
    c.label((x, y + 0.14), str(M[i][j]), pos="above", size="scriptsize")
    return x


@figure("d12-dyp-matrix-chain", size=(FULL, 2.7), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def chain(a, b):
    on = set(TREE)
    for i in range(1, N + 1):
        for j in range(i, N + 1):
            x, y = (j - 1) * C, -(i - 1) * C * 0.75
            hot = (i, j) in on
            a.polygon([(x, y), (x + C, y), (x + C, y - 0.75 * C), (x, y - 0.75 * C)], color="muted", width=0.3,
                      fill=tint("accent", 0.6) if hot else "white")
            a.label((x + C / 2, y - 0.375 * C), str(M[i][j]), pos="center", size="scriptsize")
    for k in range(1, N + 1):
        a.label(((k - 0.5) * C, 0.02), f"j={k}", pos="above", size="scriptsize", color="muted")
        a.label((-0.03, -(k - 0.5) * C * 0.75), f"i={k}", pos="left", size="scriptsize", color="muted")
    draw_tree(b, 1, N, 0.0)
