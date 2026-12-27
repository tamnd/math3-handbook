"""F8, Chapter 11, fig:mcat-isomorphism. A bijection of bases extends to the strongly minimal sets and to the models.

The program checks the picture in a finite case: G = (Z/4)^2 with D = 2G and the basis 20, 02 of D over the field with
two elements. Each bijection of two bases of D extends to an automorphism of D, and this one to an automorphism of G.
"""

from itertools import permutations, product

from mhb.figlib import FULL, figure, tint

G = list(product(range(4), repeat=2))
D = [x for x in G if x[0] % 2 == x[1] % 2 == 0]
zero = (0, 0)
bases = [(u, v) for u, v in permutations([d for d in D if d != zero], 2)]
autos = []
for a, b, c, d in product(range(4), repeat=4):
    h = {(x, y): ((a * x + c * y) % 4, (b * x + d * y) % 4) for x, y in G}
    if len(set(h.values())) == 16:
        autos.append(h)
assert len(bases) == 6
for u, v in bases:
    for p, q in bases:
        good = [h for h in autos if h[u] == p and h[v] == q]
        assert good and len({tuple(h[x] for x in D) for h in good}) == 1

ALT = ("Two nested triples of boxes side by side. On the left the basis B lies in the strongly minimal set D of M, which "
       "lies in the model M. On the right the basis C lies in the strongly minimal set D of N, in the model N. Three "
       "arrows go from left to right: g from B to C, F from D to D, and G from M to N.")


@figure("f8-mcat-isomorphism", size=(FULL * 0.88, 2.9), alt=ALT)
def isomorphism(c):
    w = 4.6
    rows = [(0.35, 1.25, r"B", r"C"), (1.75, 2.65, r"D(\mathfrak{M}, a')", r"D(\mathfrak{N}, a'')"),
            (3.15, 4.05, r"\mathfrak{M}", r"\mathfrak{N}")]
    for side, x0 in enumerate((0.0, 8.0)):
        c.rounded_rect(x0, 0, x0 + w, 4.35, 0.18, width=0.9)
        c.rounded_rect(x0 + 0.3, 0.18, x0 + w - 0.3, 2.85, 0.16, color="accent", width=0.9, fill=tint("accent", 0.88))
        c.rounded_rect(x0 + 0.6, 0.36, x0 + w - 0.6, 1.3, 0.14, color="ink", width=0.9, fill="white")
        for (lo, hi, *names), col in zip(rows, ("ink", "accent", "ink")):
            c.label((x0 + w / 2, (lo + hi) / 2), names[side], pos="center", size="small", color=col)
    for (lo, hi, *_), name, inset in zip(rows, "gFG", (0.6, 0.3, 0.0)):
        y = (lo + hi) / 2
        c.arrow((w - inset + 0.12, y), (8.0 + inset - 0.12, y), width=0.9)
        c.label((6.3, y), name, pos="above", size="footnotesize", gap=3)
    c.text((6.3, 1.52), "extends by algebraic closure", pos="center", size="scriptsize", color="muted")
    c.text((6.3, 2.92), "extends by isolated types", pos="center", size="scriptsize", color="muted")
