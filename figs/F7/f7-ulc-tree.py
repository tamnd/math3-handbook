"""F7, Chapter 1, fig:ulc-tree. The tree of the term λx.x(λy.yx)z, with its bindings.

Each λ node binds a variable in its subtree; an application node @ has the function on the left and the argument on
the right. A dashed arc goes from each bound occurrence to the λ that binds it, the nearest λ above it with the same
name. The program finds the binders with f7kit.binders and checks that the free variables are {z}, as the Go function
FreeNames gives, and that the two occurrences of x go to the outer λ and the one of y to the inner λ.
"""

from f7kit import binders, draw_tree, named_at, parse_named

from mhb.figlib import FULL, figure

M = parse_named("λx.x(λy.yx)z")
B = binders(M)
FREE = {named_at(M, p)[1] for p, b in B.items() if b is None}
assert FREE == {"z"}
assert sorted((named_at(M, p)[1], b) for p, b in B.items() if b is not None) == [("x", ""), ("x", ""), ("y", "bfa")]

H = 2.0
ALT = ("A tree drawn top down. The root is λx. Below it is an application node @ whose left child is another @ and "
       "whose right child is the variable z, drawn in a second colour because it is free. The inner @ has the variable "
       "x on the left and λy on the right. Below λy is an @ with y on the left and x on the right. Dashed arcs go from "
       "both occurrences of x up to λx and from y up to λy.")


@figure("f7-ulc-tree", size=(FULL, H), alt=ALT)
def tree(c):
    c.view(0, FULL, 0, H)
    draw_tree(c, M, (2.02, 1.85), dx=0.42, dy=0.34, bulge=0.2)
