"""A6, Chapter 12, fig:jrad-opening. The ring T_3(k), its radical J and the quotient T_3(k)/J = k x k x k.

The program works over F_2 and F_3 as test fields. It checks that the strictly upper triangular matrices J form a
two-sided ideal of T_3(k) with J^3 = 0 and J^2 != 0, and that the map to the diagonal is a ring map onto k x k x k with
kernel J. The left grid draws the three diagonal entries in ink and the three entries above the diagonal, the radical,
in the accent colour; the right grid keeps the three diagonal entries.
"""

from itertools import product

from mhb.figlib import FULL, figure

N = 3
UPPER = [(i, j) for i in range(N) for j in range(N) if i <= j]
STRICT = [(i, j) for i, j in UPPER if i < j]


def mul(a, b, p):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(N)) % p for j in range(N)) for i in range(N))


def matrices(p, cells):
    for vals in product(range(p), repeat=len(cells)):
        m = [[0] * N for _ in range(N)]
        for (i, j), v in zip(cells, vals):
            m[i][j] = v
        yield tuple(map(tuple, m))


def diag(m):
    return tuple(m[i][i] for i in range(N))


for p in (2, 3):
    T = list(matrices(p, UPPER))
    J = set(matrices(p, STRICT))
    assert len(T) == p ** 6 and len(J) == p ** 3
    for x, y in product(T, repeat=2):
        assert diag(mul(x, y, p)) == tuple(a * b % p for a, b in zip(diag(x), diag(y)))
    for x in J:
        for t in T[:: max(1, len(T) // 40)]:
            assert mul(t, x, p) in J and mul(x, t, p) in J
    assert {m for m in T if diag(m) == (0,) * N} == J
    J2 = {mul(x, y, p) for x in J for y in J}
    assert any(any(r) for m in J2 for r in m)
    assert all(not any(any(r) for r in mul(mul(x, y, p), z, p)) for x in J for y in J for z in J)

ALT = ("Left: a 3 by 3 grid for a matrix of T 3 of k. The diagonal entries a 1 1, a 2 2, a 3 3 are in ink, the three "
       "entries above the diagonal are in the accent colour and marked J, and the entries below the diagonal are 0. "
       "An arrow leads right to a grid with only the three diagonal entries, labelled T 3 of k modulo J, isomorphic "
       "to k times k times k.")

S = 0.62


def grid(c, x0, keep_upper):
    for i in range(N + 1):
        c.path([(x0 + i * S, 0), (x0 + i * S, -N * S)], color="light", width=0.5)
        c.path([(x0, -i * S), (x0 + N * S, -i * S)], color="light", width=0.5)
    for i in range(N):
        for j in range(N):
            mid = (x0 + (j + 0.5) * S, -(i + 0.5) * S)
            if i == j:
                c.label(mid, f"a_{{{i + 1}{j + 1}}}", pos="center", size="footnotesize")
            elif i < j and keep_upper:
                c.region([(x0 + j * S, -i * S), (x0 + (j + 1) * S, -i * S), (x0 + (j + 1) * S, -(i + 1) * S),
                          (x0 + j * S, -(i + 1) * S)], color="accent", k=0.8)
                c.label(mid, f"a_{{{i + 1}{j + 1}}}", pos="center", size="footnotesize", color="accent")
            elif i > j:
                c.label(mid, "0", pos="center", size="footnotesize", color="muted")


@figure("a6-jrad-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    grid(c, 0, True)
    c.label((N * S / 2, 0.25), "T_3(k)", pos="center", size="footnotesize")
    c.label((N * S + 0.15, -0.5 * S), "J", pos="right", color="accent", size="footnotesize")
    x1 = N * S + 2.0
    c.arrow((N * S + 0.5, -N * S / 2), (x1 - 0.4, -N * S / 2), color="muted", label=r"\bmod J", pos="above",
            at=0.5)
    grid(c, x1, False)
    c.label((x1 + N * S / 2, 0.25), r"T_3(k)/J \cong k \times k \times k", pos="center", size="footnotesize")
