"""F6, Chapter 10, fig:mcc-lambda. The term λx. f(x, y) as a morphism of a cartesian closed category, and its values in Set.

(a) In the context y : B, x : A, the term f(x, y) is a morphism [f(x, y)] : B × A → C. The term λx. f(x, y) in the
context y : B is its transpose B → C^A, the dashed arrow. (b) For A = {0, 1}, B = {0, 1, 2}, C = {0, 1} and f(x, y) = x
+ y mod 2, the table lists the map λx. f(x, y) : A → C for each y, as the pair of its values at 0 and 1. The program
checks the β rule for all a and y, and the η rule for all 64 maps g : B → C^A.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

A, B, C = range(2), range(3), range(2)
CA = list(product(C, repeat=len(A)))             # a map A → C is the pair of its values


def f(x, y):
    return (x + y) % 2


def lam(term):
    """The transpose B → C^A of a morphism B × A → C, given as a function of (y, x)."""
    return {y: tuple(term(y, x) for x in A) for y in B}


def ev(h, a):
    return h[a]


t = lam(lambda y, x: f(x, y))
assert t == {0: (0, 1), 1: (1, 0), 2: (0, 1)}
assert all(ev(t[y], a) == f(a, y) for a, y in product(A, B))          # β
maps = [dict(zip(B, v)) for v in product(CA, repeat=len(B))]
assert len(maps) == 64
for g in maps:
    assert lam(lambda y, x: ev(g[y], x)) == g                          # η

ALT = ("Left: B times A at the bottom left with an arrow to C at the bottom right, labelled with the meaning of f(x, y). "
       "Above B times A is C^A times A, with a dashed arrow up from B times A labelled lambda x f(x, y) times 1, and an "
       "arrow ev from C^A times A down to C. Right: a table with the columns y and lambda x f(x, y), and the rows 0 with "
       "(0, 1), 1 with (1, 0) and 2 with (0, 1), and the beta rule below.")


@figure("f6-mcc-lambda", size=(FULL, 2.0), panels=2, alt=ALT)
def lambda_fig(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    d.obj("E", (0.0, 1.5), r"C^A \times A")
    d.obj("P", (0.0, 0.0), r"B \times A")
    d.obj("C", (3.4, 0.0), "C")
    d.arr("P", "E", r"[\lambda x.\, f(x, y)] \times 1_A", side="right", dash="dashed")
    d.arr("E", "C", r"\operatorname{ev}")
    d.arr("P", "C", r"[f(x, y)]", side="right")
    a.caption = "a term as a morphism"
    xs = (0.0, 1.2)
    b.label((xs[0], 1.4), "y", size="small", pos="center")
    b.label((xs[1], 1.4), r"\lambda x.\, f(x, y)", size="small", pos="center")
    b.segment((-0.3, 1.22), (1.8, 1.22), color="muted")
    for y in B:
        yy = 1.0 - 0.28 * y
        b.label((xs[0], yy), str(y), size="small", pos="center")
        b.label((xs[1], yy), "(%d, %d)" % t[y], size="small", pos="center", color="accent")
    b.label((0.75, -0.1), r"(\lambda x.\, f(x, y))\, a = f(a, y)", size="small", pos="center", color="muted")
    b.caption = r"$f(x, y) = x + y \bmod 2$"
