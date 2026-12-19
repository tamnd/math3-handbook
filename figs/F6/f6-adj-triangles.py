"""F6, Chapter 6, fig:adj-triangles. The two triangle identities, checked for the free monoid adjunction.

Left: F(eta_X) followed by epsilon_{F(X)} is the identity of F(X). Right: eta_{G(Y)} followed by G(epsilon_Y) is the
identity of G(Y). Here F sends a set to its free monoid of words, G forgets, eta_X sends a letter to the word of
length one, and epsilon_M multiplies out a word of elements of a monoid M. The program checks the left identity on all
words of length at most 3 over X = {a, b}: F(eta_X) turns a word into the word of its one-letter words, and
epsilon_{F(X)} concatenates them back. It checks the right identity for the monoid Z/3 under addition and for {0, 1}
under multiplication: an element m becomes the word (m), which multiplies out to m.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = "ab"
words = [tuple(t) for n in range(4) for t in product(X, repeat=n)]


def eta(x):
    return (x,)                                  # a letter as a word of length one


def F(f):
    return lambda w: tuple(f(x) for x in w)      # F(f) applies f letter by letter


def eps_free(ws):
    return tuple(x for w in ws for x in w)       # the counit at a free monoid concatenates


for w in words:
    assert eps_free(F(eta)(w)) == w
    assert len(F(eta)(w)) == len(w)

for mul, unit, elems in [(lambda x, y: (x + y) % 3, 0, range(3)), (lambda x, y: x * y, 1, range(2))]:
    def eps(w):
        r = unit
        for m in w:
            r = mul(r, m)
        return r
    for m in elems:
        assert eps(eta(m)) == m
    for u in product(elems, repeat=2):           # the counit is a homomorphism
        for v in product(elems, repeat=2):
            assert eps(u + v) == mul(eps(u), eps(v))

ALT = ("Two triangles. Left: F(X) to F G F(X) by F(eta_X), then to F(X) by epsilon_{F(X)}, and a curved identity arrow "
       "from F(X) to F(X) below. Right: G(Y) to G F G(Y) by eta_{G(Y)}, then to G(Y) by G(epsilon_Y), and a curved "
       "identity arrow below.")


@figure("f6-adj-triangles", size=(FULL, 1.5), panels=2, alt=ALT)
def triangles(a, b):
    d = Diagram(a)
    d.obj("A", (0.0, 1.0), "F(X)")
    d.obj("B", (1.6, 1.0), "FGF(X)")
    d.obj("C", (3.2, 1.0), "F(X)")
    d.arr("A", "B", r"F(\eta_X)")
    d.arr("B", "C", r"\varepsilon_{F(X)}")
    d.arr("A", "C", r"1_{F(X)}", side="right", bend=-0.22, color="accent")
    a.caption = "the left triangle"
    e = Diagram(b)
    e.obj("A", (0.0, 1.0), "G(Y)")
    e.obj("B", (1.6, 1.0), "GFG(Y)")
    e.obj("C", (3.2, 1.0), "G(Y)")
    e.arr("A", "B", r"\eta_{G(Y)}")
    e.arr("B", "C", r"G(\varepsilon_Y)")
    e.arr("A", "C", r"1_{G(Y)}", side="right", bend=-0.22, color="accent")
    b.caption = "the right triangle"
