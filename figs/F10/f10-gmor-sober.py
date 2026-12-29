"""F10, Chapter 7, fig:gmor-sober. Irreducible closed sets of the Sierpinski space and of a cofinite topology.

A closed set Z is irreducible when it is not empty and is not the union of two closed sets that are both smaller
than Z. The Sierpinski space {0, 1} has the open sets {}, {1}, {0, 1}. The program lists its closed sets and finds
the irreducible ones, {0} and {0, 1}. On a set with six points the cofinite topology is discrete: every set is
closed. The program checks that its irreducible closed sets are the six singletons. On an infinite set the whole set
is irreducible too (two proper closed sets are finite), and this one has to be added by hand.
"""

from itertools import combinations

from mhb.figlib import FULL, figure


def subsets(X):
    return [frozenset(c) for r in range(len(X) + 1) for c in combinations(X, r)]


def irreducible(closed):
    out = []
    for Z in closed:
        if not Z:
            continue
        smaller = [A for A in closed if A < Z]
        if not any(A | B == Z for A in smaller for B in smaller):
            out.append(Z)
    return out


S = [0, 1]
OPEN_S = [frozenset(), frozenset({1}), frozenset(S)]
CLOSED_S = [frozenset(S) - U for U in OPEN_S]
assert set(irreducible(CLOSED_S)) == {frozenset({0}), frozenset(S)}

SIX = list(range(6))
OPEN_6 = subsets(SIX)              # each subset of a finite set has a finite complement, so each is open
CLOSED_6 = [frozenset(SIX) - U for U in OPEN_6]
assert len(CLOSED_6) == 2 ** 6
assert set(irreducible(CLOSED_6)) == {frozenset({p}) for p in SIX}

ALT = ("Two panels. In the first, two dots 0 and 1. A small closed curve goes around 0 alone, and a large one goes "
       "around both dots; an arrow from 0 to 1 is marked F0 to F1. In the second, six dots in a row with a small "
       "circle around each, and a dashed oval around all of them with dots after the last one, marked omega.")


@figure("f10-gmor-sober", size=(FULL * 0.9, 1.8), panels=2, share=False, ratios=(1.0, 1.6), alt=ALT)
def sober(a, b):
    a.view(-0.9, 2.6, -0.9, 0.9)
    a.point((0.0, 0.0), label="0", pos="below", gap=12)
    a.point((1.6, 0.0), label="1", pos="below", gap=12)
    a.circle((0.0, 0.0), 0.35, color="accent", width=0.9)
    a.rounded_rect(-0.65, -0.65, 2.25, 0.65, 0.3, color="muted", width=0.8)
    a.arrow((0.45, 0.0), (1.45, 0.0), color="accent", label="F_0 \\to F_1", pos="above", at=0.5)
    a.caption = f"{len(irreducible(CLOSED_S))} irreducible closed sets"
    b.view(-0.8, 7.6, -0.9, 0.9)
    for p in SIX:
        b.point((p, 0.0))
        b.circle((p, 0.0), 0.3, color="accent", width=0.8)
    b.label((6.3, 0.0), "\\cdots", pos="center")
    b.rounded_rect(-0.55, -0.6, 7.0, 0.6, 0.4, color="muted", width=0.8, dash="dashed")
    b.label((7.0, 0.0), "\\omega", pos="right", color="muted", gap=4)
    b.caption = f"on {len(SIX)} points: {len(irreducible(CLOSED_6))} singletons"
