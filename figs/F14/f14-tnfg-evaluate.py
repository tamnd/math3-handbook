"""F14, Chapter 10, fig:tnfg-evaluate. The square of naturality for r_v, and one element that goes through it.

The program checks r_v(ab) = a r_v(b) and r_v(1) = v for S_3 and its representation on K^3 by permutations.
"""

from itertools import permutations

import numpy as np

from mhb.figlib import FULL, figure

from _f14 import Diagram

G = list(permutations(range(3)))
mul = lambda g, h: tuple(g[h[i]] for i in range(3))
rho = lambda g: np.array([[int(g[j] == i) for j in range(3)] for i in range(3)])
rng = np.random.default_rng(0)
a0, b0, v0 = rng.integers(-5, 6, 6), rng.integers(-5, 6, 6), rng.integers(-5, 6, 3)
act = lambda a: sum(x * rho(g) for x, g in zip(a, G))
r_v = lambda a: act(a) @ v0
product = np.zeros(6, dtype=int)
for x, g in zip(a0, G):
    for y, h in zip(b0, G):
        product[G.index(mul(g, h))] += x * y
assert (r_v(product) == act(a0) @ r_v(b0)).all()       # r_v is a map of modules
assert (r_v([int(g == (0, 1, 2)) for g in G]) == v0).all()      # and r_v(1) = v

ALT = ("Left: a square of arrows. The upper row goes from K[G] to K[G] by theta at K[G], the lower row from V to V by theta "
       "at V, and both vertical arrows are r_v. Right: the same square for elements. The element 1 goes to the right to a, "
       "and a goes down to av. The element 1 goes down to v, and v goes to the right to theta_V(v) = av.")


@figure("f14-tnfg-evaluate", size=(FULL, 1.45), alt=ALT)
def evaluate(c):
    d = Diagram(c)
    for key, p, tex in (("A", (0, 1.6), "K[G]"), ("B", (2.8, 1.6), "K[G]"), ("C", (0, 0), "V"), ("D", (2.8, 0), "V")):
        d.obj(key, p, tex)
    d.arr("A", "B", r"\theta_{K[G]}")
    d.arr("C", "D", r"\theta_V", side="right")
    d.arr("A", "C", "r_v", side="right")
    d.arr("B", "D", "r_v")
    for key, p, tex in (("1", (5.3, 1.6), "1"), ("a", (8.1, 1.6), "a"), ("v", (5.3, 0), "v"),
                        ("w", (8.1, 0), r"\theta_V(v) = av")):
        d.obj(key, p, tex, color="accent" if key in "aw" else "ink")
    d.half["w"] = (0.75, 0.17)
    d.arr("1", "a", r"\theta_{K[G]}")
    d.arr("v", "w", r"\theta_V", side="right")
    d.arr("1", "v", "r_v", side="right")
    d.arr("a", "w", "r_v")
