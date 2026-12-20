"""F6, Chapter 8, fig:mnd-ultrafilter. The ultrafilters of a 3-point set X are its principal ultrafilters, so βX = X.

Each panel shows the 8 subsets of X = {a, b, c} by their Hasse diagram, with the 4 members of one ultrafilter in
colour. Left: the ultrafilter of the sets that contain a. Middle: of b. Right: of c. Of the 256 families of subsets
of X, exactly 3 are ultrafilters, and they are the principal ultrafilters of a, b and c. The program lists the
families that are closed under finite intersections and supersets, do not contain ∅, and contain A or its complement
for each A.
"""

from itertools import chain, combinations

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = frozenset("abc")
P = [frozenset(c) for c in chain.from_iterable(combinations("abc", k) for k in range(4))]
assert len(P) == 8


def is_ultra(F):
    return (frozenset() not in F and X in F
            and all(A & B in F for A in F for B in F)
            and all(B in F for A in F for B in P if A <= B)
            and all((A in F) != (X - A in F) for A in P))


families = [frozenset(A for k, A in enumerate(P) if bits >> k & 1) for bits in range(1 << 8)]
assert len(families) == 256
ultras = [F for F in families if is_ultra(F)]
principal = {x: frozenset(A for A in P if x in A) for x in "abc"}
assert len(ultras) == 3 and set(ultras) == set(principal.values())
assert all(len(F) == 4 for F in ultras)


def name(A):
    return r"\varnothing" if not A else "".join(sorted(A))


def place(A):
    dx = {"a": -0.8, "b": 0.0, "c": 0.8}
    if len(A) in (0, 3):
        return (0.0, 0.65 * len(A))
    if len(A) == 1:
        return (dx[next(iter(A))], 0.65)
    (missing,) = X - A
    return (-dx[missing], 1.3)


ALT = ("Three copies of the cube of the subsets of {a, b, c}. In the first the four sets that contain a are coloured, "
       "in the second the four that contain b, and in the third the four that contain c.")


@figure("f6-mnd-ultrafilter", size=(FULL, 1.75), panels=3, alt=ALT)
def ultra(*cs):
    for c, x in zip(cs, "abc"):
        d = Diagram(c, size="footnotesize")
        F = principal[x]
        for A in P:
            d.obj(name(A), place(A), name(A), color="accent" if A in F else "muted")
        for A in P:
            for B in P:
                if A < B and len(B) == len(A) + 1:
                    d.arr(name(A), name(B), "", color="accent" if A in F else "muted")
        c.caption = f"the sets that contain ${x}$"
