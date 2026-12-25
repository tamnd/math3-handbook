"""A7, Chapter 5, fig:intx-determinant-trick. The three steps of the determinant trick.

Left: the module M with generators m_1, ..., m_n and the map theta. Middle: theta(m_i) = sum_j p_ij m_j, written as
(theta I_n - P) m = 0. Right: multiplying by the adjugate gives det(theta I_n - P) m = 0, so the characteristic
polynomial of P at theta kills M. The program checks adj(Q) Q = det(Q) I for Q = t I - P on a sample 3 by 3 matrix and
several t, and finds x^2 + 1 for multiplication by i on Z[i].
"""

from mhb.figlib import WIDE, figure, tint


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) for j in range(len(m)))


def adj(m):
    n = len(m)
    minor = lambda i, j: [row[:j] + row[j + 1:] for k, row in enumerate(m) if k != i]
    return [[(-1) ** (i + j) * det(minor(j, i)) for j in range(n)] for i in range(n)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


P = [[1, 2, 0], [-1, 3, 4], [2, 0, -2]]
for t in range(-3, 4):
    Q = [[(t if i == j else 0) - P[i][j] for j in range(3)] for i in range(3)]
    d = det(Q)
    assert mul(adj(Q), Q) == [[d if i == j else 0 for j in range(3)] for i in range(3)]
# multiplication by i on the basis 1, i of Z[i]: i * 1 = i, i * i = -1
PI = [[0, 1], [-1, 0]]
assert all(det([[t - PI[0][0], -PI[0][1]], [-PI[1][0], t - PI[1][1]]]) == t * t + 1 for t in range(-5, 6))

ALT = ("Three rounded boxes in a row, joined by arrows. The first holds the generators m_1 to m_n of M, with theta "
       "acting on them. The second holds the equation (theta I_n - P) m = 0. The third holds det(theta I_n - P) m = 0. "
       "The arrow into the third box is marked with the adjugate.")

COL = "accent"
XS = [0.9, 3.15, 5.4]
W, H = 1.7, 1.0


@figure("a7-intx-determinant-trick", size=(WIDE, 1.5), alt=ALT)
def trick(c):
    for x in XS:
        c.rounded_rect(x - W / 2, -H / 2, x + W / 2, H / 2, 0.12, color=tint(COL, 0.35), width=0.7)
    x0 = XS[0]
    for k, (y, name) in enumerate(((0.28, "m_1"), (0.0, r"\vdots"), (-0.28, "m_n"))):
        if k != 1:
            c.point((x0 - 0.35, y), color=COL, r=1.8)
        c.label((x0 - 0.35, y), name, pos="right" if k != 1 else "center", size="footnotesize")
    c.label((x0 + 0.4, 0.0), r"\theta(M) \subseteq M", pos="center", size="scriptsize")
    c.label((XS[1], 0.18), r"\theta(m_i) = \textstyle\sum_j p_{ij} m_j", pos="center", size="scriptsize")
    c.label((XS[1], -0.2), r"(\theta I_n - P)\,\mathbf{m} = 0", pos="center", size="footnotesize")
    c.label((XS[2], 0.0), r"\det(\theta I_n - P)\,\mathbf{m} = 0", pos="center", size="scriptsize")
    c.arrow((XS[0] + W / 2 + 0.05, 0), (XS[1] - W / 2 - 0.05, 0), color=COL, width=0.7)
    c.arrow((XS[1] + W / 2 + 0.05, 0), (XS[2] - W / 2 - 0.05, 0), color=COL, width=0.7)
    c.label(((XS[1] + XS[2]) / 2, 0.08), r"\operatorname{adj}", pos="above", size="scriptsize")
    for x, words in zip(XS, ("generators of } M", "the matrix } P", "kills } M")):
        c.label((x, -H / 2 - 0.05), r"\text{" + words, pos="below", size="scriptsize", color="muted")
