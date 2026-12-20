"""F6, Chapter 10, fig:mcc-evaluation. The evaluation morphism of an exponential object in Set and of the internal hom in Vect_Q.

(a) The map ev : Z^Y × Y → Z for Y = {0, 1} and Z = {0, 1}. A row is a map g : Y → Z, written as the pair (g(0), g(1)),
and the entry in the column y is ev(g, y) = g(y). (b) The linear map ev : Hom(Q^2, Q^2) ⊗ Q^2 → Q^2 as a 2 × 8 matrix.
The basis vector E_ij ⊗ e_k goes to e_i when j = k and to 0 otherwise, where E_ij is the matrix unit. The program checks
that ev(A ⊗ v) = A v for all integer matrices A and vectors v with entries from -2 to 2. It checks in Set that f = ev ∘
(f̂ × 1_Y) for all 16 maps f : Y × Y → Z.
"""

from itertools import product

from mhb.figlib import FULL, figure

Y, Z = range(2), range(2)
ZY = list(product(Z, repeat=2))                  # the map g is the pair (g(0), g(1))
ev = {(g, y): g[y] for g in ZY for y in Y}
for vals in product(Z, repeat=4):
    f = dict(zip(product(Y, Y), vals))
    hat = {x: tuple(f[(x, y)] for y in Y) for x in Y}
    assert all(ev[(hat[x], y)] == f[(x, y)] for x, y in product(Y, Y))

# Hom(Q^2, Q^2) has the basis E_ij with the index 2 i + j; E_ij ⊗ e_k has the index 2 (2 i + j) + k
E = [[0] * 8 for _ in range(2)]
for i, j, k in product(range(2), repeat=3):
    if j == k:
        E[i][2 * (2 * i + j) + k] = 1
R = range(-2, 3)
for a, b, c, d, v0, v1 in product(R, repeat=6):
    vecA = [a, b, c, d]                          # A = [[a, b], [c, d]] in the basis E_ij
    t = [x * y for x in vecA for y in (v0, v1)]  # A ⊗ v, by the Kronecker product
    assert [sum(E[r][s] * t[s] for s in range(8)) for r in range(2)] == [a * v0 + b * v1, c * v0 + d * v1]

ALT = ("Left: a table with four rows, the maps (0, 0), (0, 1), (1, 0) and (1, 1) from Y to Z, and two columns y = 0 and "
       "y = 1. Each entry is the value of the map at y. Right: the 2 by 8 matrix of ev with the rows (1 0 0 1 0 0 0 0) and "
       "(0 0 0 0 1 0 0 1), and the formula ev(A tensor v) = A v below it.")


def sm(rows):
    return r"\left(\begin{smallmatrix}" + r" \\ ".join(" & ".join(str(x) for x in r) for r in rows) + \
        r"\end{smallmatrix}\right)"


@figure("f6-mcc-evaluation", size=(FULL, 1.6), panels=2, alt=ALT)
def evaluation(a, b):
    a.label((0.0, 1.3), "g", size="small", pos="center")
    a.label((0.9, 1.3), "y = 0", size="small", pos="center")
    a.label((1.7, 1.3), "y = 1", size="small", pos="center")
    a.segment((-0.45, 1.13), (2.1, 1.13), color="muted")
    a.segment((0.45, 1.45), (0.45, -0.15), color="muted")
    for r, g in enumerate(ZY):
        yy = 0.95 - 0.28 * r
        a.label((0.0, yy), "(%d, %d)" % g, size="small", pos="center", color="muted")
        for c, y in enumerate(Y):
            a.label((0.9 + 0.8 * c, yy), str(ev[(g, y)]), size="small", pos="center",
                    color="accent" if ev[(g, y)] else "ink")
    a.caption = r"$\operatorname{ev} \colon Z^Y \times Y \to Z$"
    b.label((0.0, 0.8), r"\operatorname{ev} = " + sm(E), size="small", pos="center")
    b.label((0.0, 0.1), r"\operatorname{ev}(A \otimes v) = A v", size="small", pos="center", color="muted")
    b.caption = r"$\operatorname{ev} \colon \operatorname{Hom}(\mathbb{Q}^2, \mathbb{Q}^2) \otimes \mathbb{Q}^2 \to \mathbb{Q}^2$"
