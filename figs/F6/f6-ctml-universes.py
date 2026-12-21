"""F6, Chapter 13, fig:ctml-universes. The two universe levels of a category.

(a) The preorder ℕ, drawn on 0, 1, 2, 3: objects and morphisms in Type 0, so u = v = 0. (b) The category of types,
drawn on Bool and Fin 3: the type of objects is Type 0, which lives in Type 1, and each set of morphisms X ⟶ Y is a
type in Type 0, so u = 1 and v = 0. (c) The one-object category of a monoid M : Type 1: its object lives in Type 0
and its morphisms, the elements of M, in Type 1, so u = 0 and v = 1. The program counts the morphisms that the panels
draw: 10 in the preorder on 0..3, 2^3 = 8 functions Fin 3 → Bool and 3^2 = 9 functions Bool → Fin 3.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram, poset_morphisms

N = range(4)
mors = poset_morphisms(N, lambda x, y: x <= y)
assert len(mors) == 10 and all(sum(1 for m in mors if m == (x, y)) <= 1 for x in N for y in N)
assert len(list(product(range(2), repeat=3))) == 8 and len(list(product(range(3), repeat=2))) == 9

LEVELS = {"nat": (0, 0), "types": (1, 0), "single": (0, 1)}       # (u, v): objects in Type u, morphisms in Type v
assert LEVELS["types"][0] == LEVELS["types"][1] + 1                # Type 0 : Type 1
assert LEVELS["single"][1] > LEVELS["single"][0]

ALT = ("Three panels. Left: the numbers 0 to 3 on a line with arrows between neighbours, labelled u equals v equals "
       "0. Middle: the types Bool and Fin 3 with arrows both ways for the 9 and 8 maps between them, labelled u equals 1 and v equals 0. Right: one "
       "object star with loops, one for each element of a monoid M in Type 1, labelled u equals 0 and v equals 1.")


@figure("f6-ctml-universes", size=(FULL, 1.5), panels=3, alt=ALT)
def universes(a, b, c):
    d = Diagram(a)
    for n in N:
        d.obj(str(n), (0.9 * n, 0.0))
    for n in range(3):
        d.arr(str(n), str(n + 1))
    a.text((1.35, -0.8), r"objects and morphisms in \texttt{Type 0}", size="scriptsize", color="muted")
    a.caption = r"$u = v = 0$"
    e = Diagram(b)
    e.obj("B", (0.0, 0.0), r"\mathtt{Bool}")
    e.obj("F", (2.0, 0.0), r"\mathtt{Fin}\ 3")
    e.arr("B", "F", r"\text{9 maps}", shift=0.14)
    e.arr("F", "B", r"\text{8 maps}", shift=0.14)
    b.text((1.0, -0.8), r"objects in \texttt{Type 0 : Type 1}", size="scriptsize", color="muted")
    b.caption = r"$u = 1,\ v = 0$"
    f = Diagram(c)
    f.obj("s", (0.0, 0.0), r"\star")
    f.loop("s", r"m \in M", angle=90)
    f.loop("s", "", angle=210)
    f.loop("s", "", angle=330)
    c.text((0.0, -0.75), r"morphisms in \texttt{M : Type 1}", size="scriptsize", color="muted")
    c.caption = r"$u = 0,\ v = 1$"
