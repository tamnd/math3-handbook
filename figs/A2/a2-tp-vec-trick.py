"""A2, Chapter 11, fig:tp-vec-trick. The map vec stacks the columns of a matrix, and vec(AXB) = (B^T (x) A) vec X.

X is a 3 x 2 matrix with entries x_ij. (a) vec X is the column of length 6 with the first column of X on top of the
second; the colours of the cells follow the column. (b) The sizes in the identity for A of size 3 x 3 and B of size
2 x 2: the matrix B^T (x) A of size 6 x 6 acts on vec X. The program builds vec X by the rule entry (i, j) goes to place
j m + i and checks vec(AXB) = (B^T (x) A) vec X on a numerical example.
"""

from tpkit import kron, table

from mhb.figlib import FULL, figure, style, tint

M, N = 3, 2
X = [[f"x_{{{i + 1}{j + 1}}}" for j in range(N)] for i in range(M)]
VEC = [[X[k % M][k // M]] for k in range(M * N)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def vec(x):
    return [x[k % len(x)][k // len(x)] for k in range(len(x) * len(x[0]))]


_A = [[1, 2, 0], [0, 1, -1], [3, 0, 1]]
_X = [[1, 4], [2, 5], [3, 6]]
_B = [[2, -1], [1, 3]]
_BT = [list(r) for r in zip(*_B, strict=True)]
assert vec(mul(mul(_A, _X), _B)) == [sum(r[k] * v for k, v in enumerate(vec(_X))) for r in kron(_BT, _A)]

ALT = ("Left: a matrix X with three rows and two columns, entries x11 to x32; the first column is shaded dark and the "
       "second light. An arrow labelled vec goes to a single column of six cells: x11, x21, x31 in the dark shade, then "
       "x12, x22, x32 in the light shade. Right: a six by six square labelled B transpose tensor A times the column "
       "vec X equals the column vec of AXB.")


def shade(i, j, v):
    return tint("accent", 0.55 if j == 0 else 0.85)


def shade_vec(i, j, v):
    return tint("accent", 0.55 if i < M else 0.85)


@figure("a2-tp-vec-trick", size=(FULL, 2.3), panels=2, ratios=(1, 1.15), alt=ALT)
def vec_trick(a, b):
    table(a, X, 0, 1.5, fill=shade, size="footnotesize")
    a.label((1, 1.6), "X", pos="above")
    a.arrow((2.4, -1.5), (3.6, -1.5), label=r"\operatorname{vec}", pos="above", at=0.5)
    table(a, VEC, 4.0, 1.5, fill=shade_vec, size="footnotesize")
    a.label((4.5, 1.6), r"\operatorname{vec} X", pos="above")
    a.caption = "the columns stacked"
    big = [["" for _ in range(6)] for _ in range(6)]
    table(b, big, 0, 1.5, cell=0.5, fill=lambda i, j, v: tint("muted", 0.9), text=False)
    b.segment((0, 0), (3, 0), color="ink", width=style.VECTOR)
    b.segment((1.5, 1.5), (1.5, -1.5), color="ink", width=style.VECTOR)
    for i in range(2):
        for j in range(2):
            b.label((0.75 + 1.5 * j, 0.75 - 1.5 * i), f"b_{{{j + 1}{i + 1}}} A", pos="center", size="footnotesize")
    b.label((1.5, 1.55), r"B^{\mathsf T} \otimes A", pos="above", size="footnotesize")
    col = [[""] for _ in range(6)]
    table(b, col, 3.4, 1.5, cell=0.5, fill=shade_vec, text=False)
    b.label((3.65, 1.55), r"\operatorname{vec} X", pos="above", size="footnotesize")
    b.label((4.5, 0), "=", pos="center")
    table(b, col, 5.0, 1.5, cell=0.5, fill=lambda i, j, v: tint("accent", 0.7), text=False)
    b.label((5.25, 1.55), r"\operatorname{vec}(AXB)", pos="above", size="footnotesize")
    b.caption = r"sizes for $3 \times 3$ $A$, $2 \times 2$ $B$"
