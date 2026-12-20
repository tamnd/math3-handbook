"""F6, Chapter 9, fig:abc-biproduct. A biproduct of two objects with its four maps, and the same four maps for Z ⊕ Z in Ab.

(a) The objects A, A ⊕ B and B, the injections i_1, i_2 and the projections p_1, p_2. The equations p_1 ∘ i_1 = 1, p_2
∘ i_2 = 1, p_2 ∘ i_1 = 0, p_1 ∘ i_2 = 0 and i_1 ∘ p_1 + i_2 ∘ p_2 = 1 make A ⊕ B a product and a coproduct. (b) The
four maps for Z ⊕ Z = Z^2 as integer matrices. The program checks the five equations as products of integer matrices.
It also checks that the projections and the injections give the product and the coproduct on all maps from Z and to Z
with entries from -3 to 3.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


i1, i2 = [[1], [0]], [[0], [1]]      # Z → Z^2
p1, p2 = [[1, 0]], [[0, 1]]          # Z^2 → Z
assert mul(p1, i1) == [[1]] and mul(p2, i2) == [[1]]
assert mul(p2, i1) == [[0]] and mul(p1, i2) == [[0]]
assert add(mul(i1, p1), mul(i2, p2)) == [[1, 0], [0, 1]]
R = range(-3, 4)
for f, g in product(R, repeat=2):                 # maps f, g: Z → Z
    pair = [[f], [g]]                              # the map (f, g): Z → Z^2
    assert mul(p1, pair) == [[f]] and mul(p2, pair) == [[g]]
    copair = [[f, g]]                              # the map [f, g]: Z^2 → Z
    assert mul(copair, i1) == [[f]] and mul(copair, i2) == [[g]]
    assert add(mul([[f]], p1), mul([[g]], p2)) == copair

ALT = ("Left: A, A plus B and B in a row. Curved arrows i_1 from A and i_2 from B go into the middle, and curved arrows "
       "p_1 and p_2 go out of it, with the five equations in the caption. Right: the same shape for Z, Z squared and Z, with "
       "the matrices of the four maps below: the column vectors (1, 0) and (0, 1) and the row vectors (1 0) and "
       "(0 1), and the sum of two matrices equal to the identity matrix.")


def shape(c, objs, names):
    d = Diagram(c, size="small", label_size="scriptsize")
    for k, x, tex in zip("ASB", (0.0, 2.2, 4.4), objs):
        d.obj(k, (x, 0.6), tex)
    j1, q1, j2, q2 = names
    d.arr("A", "S", j1, bend=0.3)
    d.arr("S", "A", q1, bend=0.3, color="accent")
    d.arr("S", "B", q2, bend=0.3, color="accent")
    d.arr("B", "S", j2, bend=0.3)


def sm(rows):
    return r"\left(\begin{smallmatrix}" + r" \\ ".join(" & ".join(str(x) for x in r) for r in rows) + \
        r"\end{smallmatrix}\right)"


@figure("f6-abc-biproduct", size=(FULL, 1.9), panels=2, alt=ALT)
def biproduct(a, b):
    shape(a, ("A", r"A \oplus B", "B"), ("i_1", "p_1", "i_2", "p_2"))
    a.caption = "a biproduct"
    shape(b, (r"\mathbb{Z}", r"\mathbb{Z}^2", r"\mathbb{Z}"), ("i_1", "p_1", "i_2", "p_2"))
    b.label((2.2, -0.3), "i_1 = " + sm(i1) + ", \\ i_2 = " + sm(i2) + ", \\ p_1 = " + sm(p1) + ", \\ p_2 = " + sm(p2),
            size="scriptsize", pos="center", box=(4.2, 0.55))
    b.label((2.2, -0.75), "i_1 p_1 + i_2 p_2 = " + sm([[1, 0], [0, 0]]) + " + " + sm([[0, 0], [0, 1]]) + " = " +
            sm([[1, 0], [0, 1]]), size="scriptsize", pos="center", box=(4.6, 0.55))
    b.caption = r"the biproduct $\mathbb{Z} \oplus \mathbb{Z}$ in $\mathsf{Ab}$"
