"""F6, Chapter 6, fig:adj-free. A map from a two-element set to S_3 and the homomorphism from the free group that it
defines.

Left: the set S = {a, b}, the inclusion of the generators eta: S → U F(S), a map phi: S → U(S_3), and the homomorphism
phi-bar: F(S) → S_3, with the underlying map U(phi-bar) dashed and U(phi-bar) eta = phi. Right: the words e, a, b, ab,
ba and b^2 of F(S) and their images in S_3, for phi(a) = (1 2) and phi(b) = (1 2 3). The program evaluates every
reduced word of length at most 4. It checks that phi-bar(uv) = phi-bar(u) phi-bar(v) for all such u and v with uv of
length at most 4, that phi-bar agrees with phi on a and b, and that phi-bar is onto S_3.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

A = Perm((2, 1, 3))           # (1 2)
B = Perm((2, 3, 1))           # (1 2 3)
E = Perm.identity(3)
GEN = {"a": A, "A": A.inv(), "b": B, "B": B.inv()}   # A and B stand for the inverses
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def reduce(w):
    out = []
    for x in w:
        if out and out[-1] == INV[x]:
            out.pop()
        else:
            out.append(x)
    return "".join(out)


def ev(w):
    g = E
    for x in w:
        g = g * GEN[x]
    return g


words = {reduce("".join(t)) for n in range(5) for t in product("aAbB", repeat=n)}
words = [w for w in words if len(w) <= 4]
assert len(words) == 1 + 4 + 12 + 36 + 108
for u in words:
    for v in words:
        uv = reduce(u + v)
        if len(uv) <= 4:
            assert ev(uv) == ev(u) * ev(v)
assert ev("a") == A and ev("b") == B
assert len({ev(w) for w in words}) == 6                    # phi-bar is onto S_3


def cyc(p):
    """The cycle notation of a permutation of {1, 2, 3}."""
    if p == E:
        return "e"
    seen, out = set(), []
    for i in range(1, 4):
        if i in seen or p[i - 1] == i:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(str(j))
            j = p[j - 1]
        out.append("(" + "\\,".join(c) + ")")
    return "".join(out)


SHOWN = ["", "a", "b", "ab", "ba", "bb"]
NAMES = {"": "e", "a": "a", "b": "b", "ab": "ab", "ba": "ba", "bb": "b^2"}
IMAGES = [cyc(ev(w)) for w in SHOWN]
assert IMAGES == ["e", "(1\\,2)", "(1\\,2\\,3)", "(2\\,3)", "(1\\,3)", "(1\\,3\\,2)"]

ALT = ("Left: a triangle with S at the left, U F(S) at the top right and U(S_3) at the bottom right; eta goes from S "
       "to U F(S), phi from S to U(S_3), and a dashed U(phi-bar) from U F(S) down to U(S_3). Right: six words of the "
       "free group in a column, each with an arrow to its image in S_3.")


@figure("f6-adj-free", size=(FULL, 2.0), panels=2, alt=ALT)
def free(a, b):
    d = Diagram(a)
    d.obj("S", (0.0, 1.6))
    d.obj("UF", (2.2, 1.6), r"U F(S)")
    d.obj("UG", (2.2, 0.0), r"U(S_3)")
    d.arr("S", "UF", r"\eta_S")
    d.arr("S", "UG", r"\varphi", side="right")
    d.arr("UF", "UG", r"U(\bar\varphi)", dash="dashed", color="accent")
    a.caption = "the universal property"
    e = Diagram(b)
    for i, w in enumerate(SHOWN):
        y = 1.75 - 0.35 * i
        e.obj("w" + w, (0.0, y), NAMES[w])
        e.obj("g" + w, (2.0, y), IMAGES[i], color="accent")
        e.arr("w" + w, "g" + w, "", color="muted")
    e.obj("F", (0.0, 2.2), r"F(S)", color="muted")
    e.obj("T", (2.0, 2.2), r"S_3", color="muted")
    b.caption = r"$\bar\varphi$ on six words"
