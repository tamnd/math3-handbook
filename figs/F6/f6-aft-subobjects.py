"""F6, Chapter 7, fig:aft-subobjects. The subobjects of a set with 3 elements are its 8 subsets.

A monomorphism into X = {1, 2, 3} in Set is a one to one map m: {1, ..., k} → X, and two of them give the same
subobject when they differ by a bijection of {1, ..., k}. Left: the two monomorphisms from a set with 2 elements onto
the subset {1, 3}, which differ by the swap of 1 and 2. Right: the 8 subsets of X by their Hasse diagram, each with
the number k! of monomorphisms {1, ..., k} → X that have it as their image. The program lists the 16 one to one maps
{1, ..., k} → X for k ≤ 3, and sorts them by the relation m' = m ∘ σ for a bijection σ. It checks that there are 8
classes, that the images of the classes are the 8 subsets, and that the class of a subset with k elements has k!
members.
"""

from itertools import permutations
from math import factorial

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = (1, 2, 3)
monos = [m for k in range(4) for m in permutations(X, k)]   # m as the tuple (m(1), ..., m(k))
assert len(monos) == 16


def same(m, n):
    return len(m) == len(n) and any(tuple(m[s[i] - 1] for i in range(len(m))) == n
                                    for s in permutations(range(1, len(m) + 1)))


classes = []
for m in monos:
    for c in classes:
        if same(m, c[0]):
            c.append(m)
            break
    else:
        classes.append([m])
assert len(classes) == 8
images = {frozenset(c[0]): len(c) for c in classes}
assert all(frozenset(m) == frozenset(c[0]) for c in classes for m in c)
assert len(images) == 8 and all(images[A] == factorial(len(A)) for A in images)


def name(A):
    return r"\varnothing" if not A else "".join(str(x) for x in sorted(A))


def place(A):
    dx = {1: -1.0, 2: 0.0, 3: 1.0}
    if len(A) in (0, 3):
        return (0.0, 0.8 * len(A))
    if len(A) == 1:
        return (dx[next(iter(A))], 0.8)
    (missing,) = set(X) - A
    return (-dx[missing], 1.6)


ALT = ("Left: a two-element set mapped into {1, 2, 3} by two maps that cross, both onto {1, 3}. Right: the cube of the "
       "subsets of {1, 2, 3}, each labelled with a count: 1 for the empty set and the singletons, 2 for the pairs and 6 "
       "for the whole set.")


@figure("f6-aft-subobjects", size=(FULL, 2.4), panels=2, alt=ALT)
def subobjects(a, b):
    for i in (1, 2):
        a.point((0.0, 1.6 - 0.6 * i), color="ink")
        a.label((0.0, 1.6 - 0.6 * i), str(i), pos="left", size="footnotesize")
    for j in X:
        a.point((1.6, 1.9 - 0.6 * j), color="accent" if j in (1, 3) else "muted")
        a.label((1.6, 1.9 - 0.6 * j), str(j), pos="right", size="footnotesize")
    a.arrow((0.08, 1.0), (1.52, 1.3), color="ink")
    a.arrow((0.08, 0.4), (1.52, 0.1), color="ink")
    a.arrow((0.08, 0.95), (1.52, 0.15), color="accent", dash="dashed")
    a.arrow((0.08, 0.45), (1.52, 1.25), color="accent", dash="dashed")
    a.label((0.8, 1.55), "m", pos="center", size="footnotesize")
    a.label((0.8, -0.15), r"m \circ \sigma", pos="center", size="footnotesize", color="accent")
    a.caption = "one subobject, two monomorphisms"
    d = Diagram(b)
    for A, c in images.items():
        d.obj(name(A), place(A), name(A))
        x, y = place(A)
        b.label((x + 0.32, y + 0.12), str(c), pos="center", size="footnotesize", color="accent")
    for A in images:
        for B in images:
            if A < B and len(B) == len(A) + 1:
                d.arr(name(A), name(B), "", color="muted")
    b.caption = r"$\operatorname{Sub}(X)$"
