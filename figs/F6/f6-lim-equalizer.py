"""F6, Chapter 5, fig:lim-equalizer. The equalizer and the coequalizer of a pair of maps.

Left: the equalizer e: E → X of f, g: X → Y, and a map h: T → X with f h = g h, which factors through E by
exactly one map, dashed. Right: the coequalizer q: Y → Q of the same pair, and a map k: Y → Z with k f = k g, which
factors through Q. The program takes the maps f, g: {0, ..., 5} → {0, ..., 3} with f(x) = x mod 4 and g(x) = 3x mod 4. It computes E = {x : f(x) = g(x)} and Q by union-find, and checks both universal properties against all
maps from sets T with at most two elements and to sets Z with at most three elements.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = range(6)
Y = range(4)
f = {x: x % 4 for x in X}
g = {x: (3 * x) % 4 for x in X}
E = [x for x in X if f[x] == g[x]]
assert E == [0, 2, 4]


def maps(A, B):
    return [dict(zip(A, v)) for v in product(B, repeat=len(A))]


for n in range(3):
    T = tuple(range(n))
    for h in maps(T, X):
        if all(f[h[t]] == g[h[t]] for t in T):
            assert sum(all(u[t] == h[t] for t in T) for u in maps(T, E)) == 1

parent = list(Y)


def find(y):
    while parent[y] != y:
        y = parent[y]
    return y


for x in X:
    parent[find(f[x])] = find(g[x])
classes = sorted({find(y) for y in Y})
q = {y: classes.index(find(y)) for y in Y}
assert len(classes) == 3 and q[1] == q[3] and len({q[0], q[1], q[2]}) == 3   # Q = {{0}, {1, 3}, {2}}
for m in range(4):
    Z = tuple(range(m))
    for k in maps(Y, Z):
        if all(k[f[x]] == k[g[x]] for x in X):
            assert sum(all(v[q[y]] == k[y] for y in Y) for v in maps(range(len(classes)), Z)) == 1

ALT = ("Left: T above E, with a dashed arrow from T down to E and an arrow h from T to X; E has an arrow e to X, "
       "and two arrows f and g go from X to Y. Right: X with two arrows f and g to Y, Y with an arrow q to Q, and an "
       "arrow k from Y to Z below, with a dashed arrow from Q down to Z.")


@figure("f6-lim-equalizer", size=(FULL, 1.6), panels=2, alt=ALT)
def equalizer(a, b):
    d = Diagram(a)
    d.obj("E", (0.0, 0.0))
    d.obj("X", (1.3, 0.0))
    d.obj("Y", (2.6, 0.0))
    d.obj("T", (0.0, 1.1))
    d.arr("E", "X", "e", side="right")
    d.arr("X", "Y", "f", shift=0.08)
    d.arr("X", "Y", "g", side="right", shift=-0.08)
    d.arr("T", "X", "h")
    d.arr("T", "E", "", dash="dashed", color="accent")
    a.caption = "the equalizer"
    e = Diagram(b)
    e.obj("X", (0.0, 1.1))
    e.obj("Y", (1.3, 1.1))
    e.obj("Q", (2.6, 1.1))
    e.obj("Z", (2.6, 0.0))
    e.arr("X", "Y", "f", shift=0.08)
    e.arr("X", "Y", "g", side="right", shift=-0.08)
    e.arr("Y", "Q", "q")
    e.arr("Y", "Z", "k", side="right")
    e.arr("Q", "Z", "", dash="dashed", color="accent")
    b.caption = "the coequalizer"
