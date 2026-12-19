"""F6, Chapter 7, fig:aft-stone-cech. A space with a dense image in a compact Hausdorff space, and the bound on its size.

Left: a continuous map f: X → K into a compact Hausdorff space factors through the closure K' of f(X), which is
compact and Hausdorff, and in which f(X) is dense. Right: why K' is not too large. Two points y and z of a Hausdorff
space with a dense set D have disjoint open neighbourhoods U and V, and the traces U ∩ D and V ∩ D tell them apart.
So y ↦ {U ∩ D : U an open set that contains y} is one to one, and the space has at most 2^(2^|D|) points. The program
takes each topology on at most 4 points and each dense set D. It checks that the map is one to one when the space is
Hausdorff, and it finds the Sierpiński space and the indiscrete space with 2 points among the spaces where it is not.
"""

from itertools import chain, combinations, product

import numpy as np

from mhb.figlib import FULL, figure

from _f6 import Diagram


def subsets(n):
    return [frozenset(c) for c in chain.from_iterable(combinations(range(n), k) for k in range(n + 1))]


def topologies(n):
    P = subsets(n)
    full, empty = frozenset(range(n)), frozenset()
    rest = [U for U in P if U not in (full, empty)]
    out = []
    for bits in product((0, 1), repeat=len(rest)):
        T = {empty, full} | {U for U, k in zip(rest, bits) if k}
        if all(U | V in T and U & V in T for U in T for V in T):
            out.append(T)
    return out


def hausdorff(n, T):
    return all(any(x in U and y in V and not U & V for U in T for V in T) for x in range(n) for y in range(n) if x != y)


def dense(D, T):
    return all(U & D for U in T if U)


def traces(y, D, T):
    return frozenset(U & D for U in T if y in U)


failures = []
for n in range(5):
    for T in topologies(n):
        for D in subsets(n):
            if not dense(D, T):
                continue
            one_to_one = len({traces(y, D, T) for y in range(n)}) == n
            if hausdorff(n, T):
                assert one_to_one and n <= 2 ** (2 ** len(D))
            elif not one_to_one:
                failures.append((n, frozenset(T), D))
sierpinski = frozenset({frozenset(), frozenset({1}), frozenset({0, 1})})
indiscrete = frozenset({frozenset(), frozenset({0, 1})})
assert (2, sierpinski, frozenset({1})) in failures and (2, indiscrete, frozenset({0})) in failures

ALT = ("Left: X with an arrow f to K, an arrow from X to K prime, the closure of f(X), and an inclusion of K prime into "
       "K. Right: an oval K prime with scattered dots for the dense set D, two points y and z, and two disjoint discs U "
       "and V around them, each with some dots inside.")


@figure("f6-aft-stone-cech", size=(FULL, 1.9), panels=2, alt=ALT)
def stone_cech(a, b):
    d = Diagram(a)
    d.obj("X", (0.0, 1.2))
    d.obj("Kp", (2.4, 1.2), r"K' = \overline{f(X)}", color="accent")
    d.obj("K", (2.4, 0.0))
    d.arr("X", "Kp", "")
    d.arr("X", "K", "f", side="right")
    d.arr("Kp", "K", r"\iota")
    a.label((2.4, 1.65), r"|K'| \le 2^{2^{|X|}}", pos="center", size="footnotesize", color="accent")
    a.caption = "the closure of the image"
    t = np.linspace(0, 2 * np.pi, 120)
    b.path([(1.6 * np.cos(s), 0.9 * np.sin(s)) for s in t], color="muted", closed=True)
    rng = np.random.default_rng(7)
    for _ in range(38):
        r, s = np.sqrt(rng.uniform(0, 1)), rng.uniform(0, 2 * np.pi)
        b.point((1.45 * r * np.cos(s), 0.8 * r * np.sin(s)), color="muted", r=1.0)
    for (cx, name, nb) in ((-0.6, "y", "U"), (0.6, "z", "V")):
        b.circle((cx, 0.0), 0.45, color="accent")
        b.point((cx, 0.0), color="accent", r=1.8)
        b.label((cx, 0.0), name, pos="below", size="footnotesize", color="accent")
        b.label((cx, 0.55), nb, pos="center", size="footnotesize", color="accent")
    b.label((1.55, 0.95), "K'", pos="center", size="footnotesize")
    b.caption = r"$U \cap D \ne V \cap D$"
