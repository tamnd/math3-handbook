"""F6, Chapter 9, fig:abc-matrices. A morphism f: Z^2 → Z^3 in Ab is a 3 × 2 matrix of morphisms Z → Z, and composition is the product of matrices.

(a) The entry f_ij = p_i ∘ f ∘ i_j: Z → Z is the composite of the injection i_j, the map f and the projection p_i.
(b) For f with the rows (1, 2), (0, 3), (4, -1) and g: Z^3 → Z with the row (1, -1, 2), the composite g ∘ f is the
row (9, -3). The program checks each f_ij against p_i ∘ f ∘ i_j, and checks g(f(x)) = 9 x_1 - 3 x_2 for all x in
Z^2 with entries from -3 to 3.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

F = [[1, 2], [0, 3], [4, -1]]
G = [[1, -1, 2]]


def apply(m, x):
    return [sum(a * b for a, b in zip(row, x)) for row in m]


def inj(j, n):          # i_j: Z → Z^n, as a function
    return lambda t: [t if k == j else 0 for k in range(n)]


def proj(i):            # p_i: Z^n → Z
    return lambda v: v[i]


for i, j in product(range(3), range(2)):
    entry = [proj(i)(apply(F, inj(j, 2)(t))) for t in range(-3, 4)]
    assert entry == [F[i][j] * t for t in range(-3, 4)]          # p_i ∘ f ∘ i_j is multiplication by f_ij
GF = [[sum(G[0][k] * F[k][j] for k in range(3)) for j in range(2)]]
assert GF == [[9, -3]]
for x in product(range(-3, 4), repeat=2):
    assert apply(G, apply(F, list(x))) == [9 * x[0] - 3 * x[1]]
    assert list(x) == [sum(inj(j, 2)(x[j])[k] for j in range(2)) for k in range(2)]   # i_1 p_1 + i_2 p_2 = 1

ALT = ("Left: a row Z, Z squared, Z cubed, Z with the arrows i_j, f and p_i, and a curved arrow f_ij from the first Z to "
       "the last one below the row. Right: Z squared, Z cubed and Z with the arrows f and g and a curved arrow g f, with "
       "the matrix product of the row (1, -1, 2) and the 3 by 2 matrix of f equal to the row (9, -3) below.")


def sm(rows):
    return r"\left(\begin{smallmatrix}" + r" \\ ".join(" & ".join(str(x) for x in r) for r in rows) + \
        r"\end{smallmatrix}\right)"


@figure("f6-abc-matrices", size=(FULL, 1.9), panels=2, alt=ALT)
def matrices(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    for k, x, tex in zip("0123", (0.0, 1.4, 2.8, 4.2), (r"\mathbb{Z}", r"\mathbb{Z}^2", r"\mathbb{Z}^3", r"\mathbb{Z}")):
        d.obj(k, (x, 0.6), tex)
    d.arr("0", "1", "i_j")
    d.arr("1", "2", "f")
    d.arr("2", "3", "p_i")
    d.arr("0", "3", "f_{ij}", bend=-0.22, side="right", color="accent")
    a.caption = "an entry of a matrix of morphisms"
    e = Diagram(b, size="small", label_size="scriptsize")
    for k, x, tex in zip("123", (0.0, 2.1, 4.2), (r"\mathbb{Z}^2", r"\mathbb{Z}^3", r"\mathbb{Z}")):
        e.obj(k, (x, 0.6), tex)
    e.arr("1", "2", "f")
    e.arr("2", "3", "g")
    e.arr("1", "3", r"g \circ f", bend=0.22, color="accent")
    b.label((2.1, -0.15), sm(G) + sm(F) + " = " + sm(GF), size="scriptsize", pos="center", box=(3.2, 0.7))
    b.caption = "composition is the product of matrices"
