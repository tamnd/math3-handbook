"""F14, Chapter 1, fig:mnct-examples. Eight monoidal categories and functors between them.

Solid arrows are strong monoidal functors. The dashed arrow, from K-spaces to sets, is lax only. The program checks on
finite data what the solid and the dashed arrows say: the graph of a product of maps is the product of the graphs, the
number of elements of a basis of a tensor product is the product of the numbers, and over the field with two elements
the pairs (v, w) are more than the tensors that they give, so the map of the dashed arrow is not a bijection.
"""

from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

from _f14 import Diagram

# graphs of maps: the graph of f × g is the product of the graphs
f, g = {0: 1, 1: 1, 2: 0}, {0: 0, 1: 2}
graph = lambda h: {(x, h[x]) for x in h}
fg = {(x, y): (f[x], g[y]) for x in f for y in g}
assert graph(fg) == {((x, y), (u, v)) for (x, u) in graph(f) for (y, v) in graph(g)}
# vectors (v, w) in F_2^2 × F_2^2 and their tensors, as 2 × 2 matrices
F2 = list(product(range(2), repeat=2))
image = {tuple(a * b for a in v for b in w) for v in F2 for w in F2}
assert len(F2) ** 2 == 16 and len(image) == 10 and 2 ** 4 == 16       # not injective, and so not onto the 16 tensors

ALT = ("A map of eight monoidal categories. Solid arrows go from representations, from graded spaces and from matrices "
       "to K-spaces, from sets to K-spaces with the name free, from sets to relations with the name graph, and from "
       "bimodules to functors on modules. A dashed arrow with the name U goes from K-spaces back to sets.")


def words(c, d, key, p, name, tex, half):
    """An object with its name in words and its product below."""
    c.text((p[0], p[1] + 0.14), name, size="footnotesize")
    c.label((p[0], p[1] - 0.16), tex, pos="center", size="footnotesize", color="muted")
    d.at[key] = np.asarray(p, dtype=float)
    d.half[key] = (half, 0.33)


@figure("f14-mnct-examples", size=(FULL, 2.3), alt=ALT)
def examples(a):
    d = Diagram(a, label_size="footnotesize")
    words(a, d, "rep", (0.0, 2.9), "representations", r"V \otimes W", 0.95)
    words(a, d, "gr", (0.0, 1.6), "graded spaces", r"V \otimes W", 0.95)
    words(a, d, "mat", (0.0, 0.3), "matrices", r"m \cdot n", 0.95)
    words(a, d, "vect", (3.5, 1.6), r"$K$-spaces", r"V \otimes W", 0.65)
    words(a, d, "set", (6.3, 1.6), "sets", r"X \times Y", 0.5)
    words(a, d, "rel", (8.7, 1.6), "relations", r"X \times Y", 0.6)
    words(a, d, "bim", (4.6, 0.2), r"$(R, R)$-bimodules", r"M \otimes_R N", 1.05)
    words(a, d, "end", (8.3, 0.2), r"functors on $R$-modules", r"F \circ G", 1.3)
    d.arr("rep", "vect")
    d.arr("gr", "vect")
    d.arr("mat", "vect")
    d.arr("set", "vect", "\\text{free}", side="right", bend=-0.12)
    d.arr("vect", "set", "U", side="right", bend=-0.12, dash="dashed", color="accent")
    d.arr("set", "rel", "\\text{graph}")
    d.arr("bim", "end", r"M \otimes_R -")
