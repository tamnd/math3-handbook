"""D6, Chapter 6, fig:rskc-growth. The growth diagram of w = 2 4 1 3 (prop:rskc-local-rules, thm:rskc-symmetry).

The square in row i and column j holds an X if w_i = j. The corner (i, j) carries the shape of the insertion
tableau of the letters at most j among w_1, ..., w_i. The program computes this table in two ways, by insertion
and by the local rules, and checks that they agree. It checks the rows of the table, that the chain on the bottom
edge gives P(w) = 1 3 | 2 4, that the chain on the right edge gives Q(w) = 1 2 | 3 4, and that the transposed table
is the table of the inverse permutation 3 1 4 2.
"""

from mhb.figlib import FULL, figure, tint

W = [2, 4, 1, 3]
N = len(W)


def insert(rows, x):
    rows = [list(r) for r in rows]
    for r in range(len(rows) + 1):
        if r == len(rows):
            rows.append([x])
            return rows
        row = rows[r]
        c = next((k for k, v in enumerate(row) if v > x), len(row))
        if c == len(row):
            row.append(x)
            return rows
        row[c], x = x, row[c]
    raise AssertionError("unreachable")


def shape(rows):
    return tuple(len(r) for r in rows)


def by_insertion(w):
    n = len(w)
    g = [[()] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(n + 1):
            rows = []
            for v in w[:i]:
                if v <= j:
                    rows = insert(rows, v)
            g[i][j] = shape(rows)
    return g


def add_cell(p, r):
    p = list(p)
    if r == len(p):
        p.append(1)
    else:
        p[r] += 1
    return tuple(p)


def local_rule(nu, mu, kappa, x):
    if x:
        assert nu == mu == kappa
        return add_cell(nu, 0)
    if kappa == nu:
        return mu
    if mu == nu:
        return kappa
    if mu != kappa:
        m = max(len(mu), len(kappa))
        return tuple(max(mu[k] if k < len(mu) else 0, kappa[k] if k < len(kappa) else 0) for k in range(m))
    r = next(k for k in range(len(mu)) if k >= len(nu) or mu[k] != nu[k])
    return add_cell(mu, r + 1)


def by_rules(w):
    n = len(w)
    g = [[()] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            g[i][j] = local_rule(g[i - 1][j - 1], g[i - 1][j], g[i][j - 1], w[i - 1] == j)
    return g


def chain_tableau(chain):
    t = []
    for k in range(1, len(chain)):
        a, b = chain[k - 1], chain[k]
        r = next(q for q in range(len(b)) if q >= len(a) or a[q] != b[q])
        if r == len(t):
            t.append([])
        t[r].append(k)
    return t


G = by_rules(W)
assert G == by_insertion(W)
assert G[1] == [(), (), (1,), (1,), (1,)]
assert G[2] == [(), (), (1,), (1,), (2,)]
assert G[3] == [(), (1,), (1, 1), (1, 1), (2, 1)]
assert G[4] == [(), (1,), (1, 1), (2, 1), (2, 2)]
P = chain_tableau(G[N])
Q = chain_tableau([G[i][N] for i in range(N + 1)])
assert P == [[1, 3], [2, 4]] and Q == [[1, 2], [3, 4]]
INV = [W.index(v) + 1 for v in range(1, N + 1)]
assert INV == [3, 1, 4, 2]
GI = by_rules(INV)
assert all(GI[i][j] == G[j][i] for i in range(N + 1) for j in range(N + 1))

S = 1.3
MARK = tint("accent", 0.72)


def name(p):
    return r"\varnothing" if not p else "".join(str(v) for v in p)


ALT = ("A four by four grid of squares. The squares in row 1 column 2, row 2 column 4, row 3 column 1 and row 4 "
       "column 3 are shaded and hold an X. Each of the 25 corners carries a partition. The top row and the left "
       "column of corners carry the empty partition. The second row of corners reads empty, empty, 1, 1, 1; the "
       "third reads empty, empty, 1, 1, 2; the fourth reads empty, 1, 11, 11, 21; the bottom row reads empty, 1, "
       "11, 21, 22. The bottom edge and the right edge are thick. On the right, the tableau P with the rows 1 3 "
       "and 2 4, from the bottom edge, and the tableau Q with the rows 1 2 and 3 4, from the right edge.")


@figure("d6-rskc-growth", size=(FULL, 2.7), alt=ALT)
def growth(c):
    for i in range(1, N + 1):
        j = W[i - 1]
        x0, y0 = (j - 1) * S, -(i - 1) * S
        c.polygon([(x0, y0), (x0 + S, y0), (x0 + S, y0 - S), (x0, y0 - S)], fill=MARK, width=0.0)
        d = 0.2 * S
        c.segment((x0 + d, y0 - d), (x0 + S - d, y0 - S + d), width=1.0)
        c.segment((x0 + d, y0 - S + d), (x0 + S - d, y0 - d), width=1.0)
    for k in range(N + 1):
        c.segment((k * S, 0.0), (k * S, -N * S), width=0.5)
        c.segment((0.0, -k * S), (N * S, -k * S), width=0.5)
    c.segment((0.0, -N * S), (N * S, -N * S), width=2.2)
    c.segment((N * S, 0.0), (N * S, -N * S), width=2.2)
    for k in range(1, N + 1):
        c.label(((k - 0.5) * S, 0.62), str(k), pos="center", size="footnotesize")
        c.label((-0.62, -(k - 0.5) * S), str(k), pos="center", size="footnotesize")
    c.label((0.5 * N * S, 1.15), r"\text{letter } j", pos="center", size="footnotesize")
    c.label((-1.45, -0.5 * N * S), r"\text{place } i", pos="center", size="footnotesize")
    for i in range(N + 1):
        for j in range(N + 1):
            c.label((j * S, -i * S), name(G[i][j]), pos="center", size="footnotesize", halo=True)
    tx, cell = N * S + 2.2, 0.75
    for label, rows, y0, note in (("P", P, -0.6, r"\text{bottom edge}"), ("Q", Q, -3.2, r"\text{right edge}")):
        c.label((tx - 0.55, y0 - cell), label, pos="center", size="small")
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                x, y = tx + j * cell, y0 - i * cell
                c.polygon([(x, y), (x + cell, y), (x + cell, y - cell), (x, y - cell)], width=0.6)
                c.label((x + cell / 2, y - cell / 2), str(v), pos="center", size="small")
        c.label((tx + cell, y0 - 2 * cell - 0.35), note, pos="center", size="footnotesize")
