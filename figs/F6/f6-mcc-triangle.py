"""F6, Chapter 10, fig:mcc-triangle. The triangle of a monoidal category, and the triangle in (Set, ×, 1).

(a) The associator α_{A, I, B} followed by 1_A ⊗ λ_B equals ρ_A ⊗ 1_B, as maps (A ⊗ I) ⊗ B → A ⊗ B. (b) In Set with the
product and the point 1 = {∗}, both paths send ((a, ∗), b) to (a, b). The program checks the triangle on all six
elements for A = {0, 1} and B = {0, 1, 2}. It also checks the pentagon for the associator ((a, b), c) ↦ (a, (b, c)) on
all 12 elements of four sets of sizes 2, 1, 3 and 2.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

STAR = "*"
A, B = range(2), range(3)


def assoc(t):
    (a, b), c = t
    return (a, (b, c))


def lam(t):                 # λ: 1 × B → B
    assert t[0] == STAR
    return t[1]


def rho(t):                 # ρ: A × 1 → A
    assert t[1] == STAR
    return t[0]


for a, b in product(A, B):
    v = ((a, STAR), b)
    w = assoc(v)
    assert (w[0], lam(w[1])) == (rho(v[0]), v[1]) == (a, b)
for v in product(range(2), [STAR], range(3), range(2)):
    x = (((v[0], v[1]), v[2]), v[3])
    top = assoc(assoc(x))
    l = assoc((assoc(x[0]), x[1]))
    assert top == (l[0], assoc(l[1]))

ALT = ("Left: a triangle with (A tensor I) tensor B at the top left, A tensor (I tensor B) at the top right and A tensor "
       "B at the bottom, with the arrows alpha, 1 tensor lambda and rho tensor 1. Right: the same triangle for sets, "
       "with the elements ((a, star), b), (a, (star, b)) and (a, b).")


def triangle(c, objs, names):
    d = Diagram(c, size="small", label_size="scriptsize")
    d.obj("L", (0.0, 1.2), objs[0])
    d.obj("R", (3.4, 1.2), objs[1])
    d.obj("B", (1.7, 0.0), objs[2])
    d.arr("L", "R", names[0])
    d.arr("R", "B", names[1])
    d.arr("L", "B", names[2], side="right")


@figure("f6-mcc-triangle", size=(FULL, 1.7), panels=2, alt=ALT)
def triangle_fig(a, b):
    triangle(a, (r"(A \otimes I) \otimes B", r"A \otimes (I \otimes B)", r"A \otimes B"),
             (r"\alpha_{A, I, B}", r"1_A \otimes \lambda_B", r"\rho_A \otimes 1_B"))
    a.caption = "the triangle"
    triangle(b, (r"((a, \ast), b)", r"(a, (\ast, b))", r"(a, b)"),
             (r"\alpha", r"1 \times \lambda", r"\rho \times 1"))
    b.caption = r"in $(\mathsf{Set}, \times, 1)$"
