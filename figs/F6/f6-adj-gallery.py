"""F6, Chapter 6, fig:adj-gallery. The three functors D ⊣ U ⊣ I between sets and spaces.

The discrete functor D and the indiscrete functor I go from Set to Top, and the forgetful functor U goes back. D is
left adjoint to U, and U is left adjoint to I. The program lists all topologies on sets with at most 3 points: there
are 1, 1, 4 and 29 of them. For each space X and each set S with at most 3 elements, it counts the continuous maps
D(S) → X and X → I(S), and checks that they are all the maps of sets S → U(X) and U(X) → S.
"""

from itertools import chain, combinations, product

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


def continuous(f, T1, T2):
    return all(frozenset(x for x in range(len(f)) if f[x] in V) in T1 for V in T2)


assert [len(topologies(n)) for n in range(4)] == [1, 1, 4, 29]
for n in range(4):
    for T in topologies(n):
        for m in range(4):
            discrete, indiscrete = set(subsets(m)), {frozenset(), frozenset(range(m))}
            maps_in = list(product(range(n), repeat=m))            # S → U(X)
            maps_out = list(product(range(m), repeat=n))           # U(X) → S
            assert sum(continuous(f, discrete, T) for f in maps_in) == len(maps_in)
            assert sum(continuous(f, T, indiscrete) for f in maps_out) == len(maps_out)
            if m == 2 and n == 2 and len(T) == 2:                  # the indiscrete X: not every map from X to D(S)
                assert sum(continuous(f, T, discrete) for f in maps_out) == 2

ALT = ("Set on the left and Top on the right. Three arrows: D from Set to Top at the top, U from Top to Set in the "
       "middle, and I from Set to Top at the bottom. The symbol bot, for an adjunction with the left adjoint above, stands between D and U, and between U "
       "and I.")


@figure("f6-adj-gallery", size=(FULL, 1.6), alt=ALT)
def gallery(c):
    d = Diagram(c)
    d.obj("Set", (0.0, 0.0), r"\mathsf{Set}")
    d.obj("Top", (3.0, 0.0), r"\mathsf{Top}")
    d.arr("Set", "Top", "D", bend=0.35)
    d.arr("Top", "Set", "U", side="right", color="accent")
    d.arr("Set", "Top", "I", side="right", bend=-0.35)
    c.label((1.5, 0.29), r"\bot", pos="center", size="small", color="muted")
    c.label((1.5, -0.29), r"\bot", pos="center", size="small", color="muted")
