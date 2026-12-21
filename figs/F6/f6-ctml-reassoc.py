"""F6, Chapter 13, fig:ctml-reassoc. A square and its reassoc form.

(a) The square f ≫ g = h ≫ k on the finite sets W = {0, 1, 2, 3}, X = {0, 1}, Y = {0, ..., 9} and Z = {0, 1, 2}, with
f(w) = w mod 2, g(x) = 2x, h(w) = 3w and k(y) = 2 (y mod 2). (b) The lemma square_assoc: the same square followed by
l : Z → {0, 1}, l(0) = 0, l(1) = l(2) = 1. The program checks both paths of each panel on all of W.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram, compose

W, X, Y, Z, V = range(4), range(2), range(10), range(3), range(2)
f = {w: w % 2 for w in W}
g = {x: 2 * x for x in X}
h = {w: 3 * w for w in W}
k = {y: 2 * (y % 2) for y in Y}
l = {0: 0, 1: 1, 2: 1}
assert set(f.values()) <= set(X) and set(g.values()) <= set(Z) and set(h.values()) <= set(Y)
assert set(k.values()) <= set(Z) and set(l.values()) <= set(V)
top, bottom = compose(g, f), compose(k, h)                         # f ≫ g and h ≫ k
assert top == bottom and [top[w] for w in W] == [0, 2, 0, 2]
assert compose(l, top) == compose(l, bottom) and [compose(l, top)[w] for w in W] == [0, 1, 0, 1]

ALT = ("Left: a square with W at the top left, X at the top right, Y at the bottom left and Z at the bottom right, "
       "and arrows f, g, h, k. Right: the same square with one more arrow l from Z to a set with two elements.")


def square(c):
    d = Diagram(c)
    d.obj("W", (0.0, 0.0))
    d.obj("X", (1.6, 0.0))
    d.obj("Y", (0.0, -1.2))
    d.obj("Z", (1.6, -1.2))
    d.arr("W", "X", "f")
    d.arr("X", "Z", "g")
    d.arr("W", "Y", "h", side="right")
    d.arr("Y", "Z", "k", side="right")
    return d


@figure("f6-ctml-reassoc", size=(FULL, 1.7), panels=2, alt=ALT)
def reassoc(a, b):
    square(a)
    a.caption = r"\texttt{square}: $f \gg g = h \gg k$"
    d = square(b)
    d.obj("V", (3.0, -1.2), r"\{0, 1\}")
    d.arr("Z", "V", "l", color="accent")
    b.caption = r"\texttt{square\_assoc}: $f \gg g \gg l = h \gg k \gg l$"
