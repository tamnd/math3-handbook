"""F6, Chapter 6, fig:adj-hom-sets. The natural bijection of hom-sets of the free monoid adjunction, as two columns of arrows.

Left: the four monoid homomorphisms from the free monoid on S = {a, b} to the monoid Z/2 under addition. Right: the
four maps from S to U(Z/2). The bijection sends a homomorphism h to its restriction to the letters, the map
U(h) eta_S. The program lists all maps from the words of length at most 3 to Z/2, and keeps those that send the
empty word to 0 and a concatenation uv to h(u) + h(v). It checks that exactly four remain, that they are the four
maps of the left column, and that restriction is a bijection onto the maps S → Z/2. It also checks the naturality in
S for the map u: {c} → S with u(c) = a.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

S = "ab"
WORDS = ["".join(t) for n in range(4) for t in product(S, repeat=n)]
assert len(WORDS) == 15

homs = []
for values in product(range(2), repeat=len(WORDS)):
    h = dict(zip(WORDS, values))
    if h[""] != 0:
        continue
    if all(h[u + v] == (h[u] + h[v]) % 2 for u in WORDS for v in WORDS if len(u + v) <= 3):
        homs.append(h)
assert len(homs) == 4

COLUMN = [
    (lambda w: 0, "0", (0, 0)),
    (lambda w: w.count("a") % 2, r"|w|_a \bmod 2", (1, 0)),
    (lambda w: w.count("b") % 2, r"|w|_b \bmod 2", (0, 1)),
    (lambda w: len(w) % 2, r"|w| \bmod 2", (1, 1)),
]
for h in homs:
    matches = [i for i, (f, _, _) in enumerate(COLUMN) if all(h[w] == f(w) for w in WORDS)]
    assert len(matches) == 1
    assert (h["a"], h["b"]) == COLUMN[matches[0]][2]               # the restriction U(h) eta_S
assert sorted((h["a"], h["b"]) for h in homs) == sorted(product(range(2), repeat=2))

# naturality in S: for u: {c} → S with u(c) = a, restricting h ∘ F(u) to c gives (U(h) eta_S) ∘ u
for h in homs:
    Fu = {w: w.replace("c", "a") for w in ["", "c", "cc", "ccc"]}
    assert h[Fu["c"]] == h["a"]

ALT = ("Two columns of four arrows each. Left: four homomorphisms from F(S) to Z/2, labelled w maps to 0, to the number "
       "of a's mod 2, to the number of b's mod 2 and to the length mod 2. Right: four maps from S to Z/2, given by the "
       "values on a and b. Horizontal double arrows join each homomorphism to its restriction.")


@figure("f6-adj-hom-sets", size=(FULL, 1.9), alt=ALT)
def hom_sets(c):
    d = Diagram(c)
    d.obj("L", (0.6, 2.0), r"\mathsf{Mon}(F(S), \mathbb{Z}/2)", color="muted")
    d.obj("R", (4.6, 2.0), r"\mathsf{Set}(S, U(\mathbb{Z}/2))", color="muted")
    for i, (_, name, (va, vb)) in enumerate(COLUMN):
        y = 1.4 - 0.45 * i
        d.obj(f"l{i}", (0.6, y), r"w \mapsto " + name)
        d.obj(f"r{i}", (4.6, y), rf"a \mapsto {va},\ b \mapsto {vb}", color="accent")
        d.arr(f"l{i}", f"r{i}", r"\varphi" if i == 0 else "", color="muted")
