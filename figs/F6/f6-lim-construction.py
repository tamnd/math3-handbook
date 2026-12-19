"""F6, Chapter 5, fig:lim-construction. A limit as an equalizer of two maps between products.

For a diagram D: J → C, the limit L is the equalizer of s, t: ∏_i D(i) → ∏_{u: i → j} D(j), where the component
of s at u: i → j is the projection to D(j), and the component of t at u is D(u) after the projection to D(i). The
program takes 300 random diagrams of finite sets on each of the shape • → • ← • and the parallel pair, computes the limit
as the set of compatible families and as this equalizer, and checks that the two are the same set.
"""

import random
from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

rng = random.Random(5)
SHAPES = {"cospan": (3, [(0, 2), (1, 2)]), "pair": (2, [(0, 1), (0, 1)])}

for trial in range(300):
    for n, arrows in SHAPES.values():
        size = [rng.randint(1, 4) for _ in range(n)]
        mor = [(i, i, list(range(size[i]))) for i in range(n)]   # the identities, then the arrows
        mor += [(i, j, [rng.randrange(size[j]) for _ in range(size[i])]) for i, j in arrows]
        families = [x for x in product(*map(range, size)) if all(m[x[i]] == x[j] for i, j, m in mor)]
        s = {x: tuple(x[j] for i, j, m in mor) for x in product(*map(range, size))}
        t = {x: tuple(m[x[i]] for i, j, m in mor) for x in product(*map(range, size))}
        equalizer = [x for x in s if s[x] == t[x]]
        assert sorted(families) == sorted(equalizer)

ALT = ("A row: L, an arrow e to the product over the objects i of D of i, and two parallel arrows s and t to the "
       "product over the morphisms u from i to j of D of j.")


@figure("f6-lim-construction", size=(FULL, 1.1), alt=ALT)
def construction(c):
    d = Diagram(c)
    d.obj("L", (0.0, 0.0))
    d.obj("P", (1.9, 0.0), r"\prod_{i} D(i)")
    d.half["P"] = (0.5, 0.3)
    d.obj("Q", (4.3, 0.0), r"\prod_{u \colon i \to j} D(j)")
    d.half["Q"] = (0.75, 0.3)
    d.arr("L", "P", "e")
    d.arr("P", "Q", "s", shift=0.09)
    d.arr("P", "Q", "t", side="right", shift=-0.09)
