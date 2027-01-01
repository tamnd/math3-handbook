"""A14, Chapter 10, fig:cln-clone-hom. The term t = F(x_1, G(x_1, x_2)) as a tree, read in A on the left and in
B on the right, with the clone homomorphism t^A -> t^B between them. Checked on A = Z/4 and its image B = Z/2,
with F = addition and G = multiplication: t^B(a mod 2) = t^A(a) mod 2 at all 16 inputs, so the rule
t^A -> t^B is well defined on this term, as Theorem thm:cln-birkhoff-clone says for B in V(A)."""

from itertools import product

from mhb.figlib import figure


def t_A(a1, a2):
    return (a1 + a1 * a2) % 4


def t_B(a1, a2):
    return (a1 + a1 * a2) % 2


for a1, a2 in product(range(4), repeat=2):
    assert t_B(a1 % 2, a2 % 2) == t_A(a1, a2) % 2

ALT = ("Two trees of the same shape side by side, joined by an arrow labelled xi from left to right. The left tree "
       "has the root F superscript A with the children x1 and G superscript A, and G superscript A has the "
       "children x1 and x2. The right tree is the same with the superscript B.")

NODES = {"F": (0.0, 1.6), "x1": (-0.75, 0.8), "G": (0.75, 0.8), "y1": (0.25, 0.0), "y2": (1.25, 0.0)}
EDGES = [("F", "x1"), ("F", "G"), ("G", "y1"), ("G", "y2")]


def tree(c, dx, s):
    names = {"F": f"F^{s}", "x1": "x_1", "G": f"G^{s}", "y1": "x_1", "y2": "x_2"}
    for k, (x, y) in NODES.items():
        c.label((x + dx, y), names[k], pos="center", size="scriptsize")
    for p, q in EDGES:
        (x0, y0), (x1, y1) = NODES[p], NODES[q]
        f = 0.28
        c.segment((x0 + dx + f * (x1 - x0), y0 + f * (y1 - y0)), (x1 + dx - f * (x1 - x0), y1 - f * (y1 - y0)),
                  color="muted", width=0.6)


@figure("a14-cln-clone-hom", size=(4.4, 1.7), alt=ALT)
def clone_hom(c):
    tree(c, 0.0, "A")
    tree(c, 4.2, "B")
    c.arrow((1.7, 0.9), (2.9, 0.9), color="series1")
    c.label((2.3, 1.05), r"\xi", pos="above", size="scriptsize", color="series1")
