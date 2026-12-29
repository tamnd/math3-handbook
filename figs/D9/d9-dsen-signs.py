"""D9, Chapter 3, fig:dsen-signs. The cube Q_3 with the signs of Huang's matrix A_3 on its edges; the vertex with the
number u = u_1 + 2 u_2 + 4 u_3 (u_j = 1 when x_j = -1) is drawn with the face u_3 = 0 outside. Checked: A_3 built by
the block rule is symmetric with A_3^2 = 3I, its entries follow the sign rule of the text, the dashed edges are 2-3,
4-5, 4-6 and 5-7, and each of the six faces has an odd number of dashed edges."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from itertools import combinations  # noqa: E402


def signed(n):
    if n == 1:
        return [[0, 1], [1, 0]]
    a, m = signed(n - 1), 2 ** (n - 1)
    eye = [[int(i == j) for j in range(m)] for i in range(m)]
    return [a[i] + eye[i] for i in range(m)] + [eye[i] + [-v for v in a[i]] for i in range(m)]


A = signed(3)
N = 8
bit = lambda u, j: (u >> (j - 1)) & 1  # noqa: E731
assert all(A[u][v] == A[v][u] for u in range(N) for v in range(N))
assert all(sum(A[u][k] * A[k][v] for k in range(N)) == 3 * (u == v) for u in range(N) for v in range(N))
for u in range(N):
    for v in range(N):
        d = u ^ v
        if d in (1, 2, 4):
            i = d.bit_length()
            assert A[u][v] == (-1) ** sum(bit(u, j) for j in range(i + 1, 4))
        else:
            assert A[u][v] == 0
EDGES = [(u, v) for u, v in combinations(range(N), 2) if A[u][v]]
MINUS = [(u, v) for u, v in EDGES if A[u][v] < 0]
assert len(EDGES) == 12 and MINUS == [(2, 3), (4, 5), (4, 6), (5, 7)]
for j in (1, 2, 3):
    for b in (0, 1):
        face = [(u, v) for u, v in EDGES if bit(u, j) == b and bit(v, j) == b]
        assert len(face) == 4 and sum(e in MINUS for e in face) % 2 == 1
        if j == 3:
            assert sum(e in MINUS for e in face) == (3 if b == 1 else 1)

ALT = ("A cube drawn as a large square with a small square inside it and four lines that join their corners. The "
       "corners carry the numbers 0 to 7, with 0, 1, 3, 2 on the outer square and 4, 5, 7, 6 on the inner one. Four "
       "edges are dashed: 2 to 3, 4 to 5, 4 to 6 and 5 to 7. The other eight edges are solid.")


def at(u):
    s = 1.0 if bit(u, 3) == 0 else 0.45
    return (s * (2 * bit(u, 1) - 1), s * (1 - 2 * bit(u, 2)))


@figure("d9-dsen-signs", size=(2.6, 2.4), aspect="equal", alt=ALT)
def draw(c):
    for u, v in EDGES:
        c.segment(at(u), at(v), color="accent" if A[u][v] < 0 else "ink",
                  width=style.CURVE if A[u][v] < 0 else style.VECTOR,
                  dash="dashed" if A[u][v] < 0 else "solid")
    for u in range(N):
        px, py = at(u)
        if bit(u, 3) == 1:    # the inner square: the label goes inside it, off the diagonal edges
            pos = ("below" if py > 0 else "above") + (" left" if px > 0 else " right")
        else:
            pos = ("above" if py > 0 else "below") + (" right" if px > 0 else " left")
        c.point(at(u), str(u), pos=pos, r=2.0)
