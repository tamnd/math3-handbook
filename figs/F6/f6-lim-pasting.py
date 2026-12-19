"""F6, Chapter 5, fig:lim-pasting. The pasting lemma for pullbacks.

Left: two squares side by side, A → B → C over D → E → F, each with the corner mark of a pullback. Right: the outer
rectangle, A → C over D → F, which is then a pullback too. The program takes 300 random maps d: D → E, e: E → F and
c: C → F of sets with at most four elements. It forms B = E ×_F C and A = D ×_E B as sets of pairs, and checks that
(x, (y, z)) ↦ (x, z) is a bijection from A to D ×_F C. It also checks the converse half of the lemma on the same
data: when the outer rectangle and the right square are pullbacks, the left square is one.
"""

import random

from mhb.figlib import FULL, figure

from _f6 import Diagram

rng = random.Random(5)


def fibre(X, Y, f, g):
    """The fibre product of f: X → Z and g: Y → Z as the list of pairs (x, y) with f(x) = g(y)."""
    return [(x, y) for x in X for y in Y if f[x] == g[y]]


for trial in range(300):
    nD, nE, nF, nC = (rng.randint(1, 4) for _ in range(4))
    D, E, F, C = range(nD), range(nE), range(nF), range(nC)
    d = {x: rng.randrange(nE) for x in D}
    e = {y: rng.randrange(nF) for y in E}
    c = {z: rng.randrange(nF) for z in C}
    B = fibre(E, C, e, c)                       # the right square
    A = fibre(D, B, d, {b: b[0] for b in B})    # the left square
    outer = fibre(D, C, {x: e[d[x]] for x in D}, c)
    image = [(x, b[1]) for x, b in A]
    assert sorted(image) == sorted(outer) and len(set(image)) == len(image)
    # Converse: the map A' = outer → D ×_E B, (x, z) ↦ (x, (d(x), z)), is a bijection.
    back = [(x, (d[x], z)) for x, z in outer]
    assert sorted(back) == sorted(A)
assert trial == 299

ALT = ("Left: two squares side by side, with the top row A, B, C and the bottom row D, E, F, vertical arrows from "
       "each top object to the one below it, and a corner mark at A and at B. Right: one rectangle with A and C on "
       "top and D and F below, with a corner mark at A.")


def square(dg, names, xs, marks):
    top, bot = names
    for k, x in zip(top, xs):
        dg.obj(k, (x, 0.0))
    for k, x in zip(bot, xs):
        dg.obj(k, (x, -1.1))
    for row in (top, bot):
        for s, t in zip(row, row[1:]):
            dg.arr(s, t, "")
    for s, t in zip(top, bot):
        dg.arr(s, t, "")
    for x in marks:
        dg.c.path([(x + 0.22, -0.42), (x + 0.42, -0.42), (x + 0.42, -0.22)], color="ink")


@figure("f6-lim-pasting", size=(FULL, 1.5), panels=2, ratios=(1.4, 1), alt=ALT)
def pasting(a, b):
    square(Diagram(a), ("ABC", "DEF"), (0.0, 1.2, 2.4), (0.0, 1.2))
    a.caption = "two pullback squares"
    square(Diagram(b), ("AC", "DF"), (0.0, 1.6), (0.0,))
    b.caption = "the outer rectangle is a pullback"
