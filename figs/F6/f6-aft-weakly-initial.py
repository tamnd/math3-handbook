"""F6, Chapter 7, fig:aft-weakly-initial. An initial object from a weakly initial set, by a product and an equalizer.

Left: the proof of the theorem. A weakly initial set w_1, ..., w_k, its product P with the projections, the
endomorphisms s of P, and the equalizer e: E → P of all of them. Each object X gets a morphism from some w_i, and so
from P and from E. Right: the same steps in the category of the pairs (G, g) of a finite group G of exponent dividing
6 and an element g of G. A morphism (G, g) → (H, h) is a homomorphism that sends g to h. The four cyclic groups Z/1,
Z/2, Z/3 and Z/6, each with the generator 1, form a weakly initial set, since each (G, g) receives a morphism from
the cyclic group that g generates. Their product is P = Z/2 × Z/3 × Z/6 with p = (1, 1, 1), and the equalizer of the
endomorphisms of (P, p) is the subgroup that p generates, a copy of Z/6. The program lists the 1296 endomorphisms of
the group P, keeps the 36 that fix p, and checks that the elements fixed by all of them are the 6 multiples of p. It
then checks that (Z/6, 1) has exactly one morphism to each pair (G, g) with G a product of at most two of the groups
Z/2, Z/3 and Z/6.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

MODS = (2, 3, 6)                                        # P = Z/2 × Z/3 × Z/6
ELEMS = list(product(*(range(m) for m in MODS)))


def add(x, y, mods=MODS):
    return tuple((a + b) % m for a, b, m in zip(x, y, mods))


def mul(k, x, mods=MODS):
    return tuple((k * a) % m for a, m in zip(x, mods))


def order(x, mods=MODS):
    k = 1
    while mul(k, x, mods) != tuple(0 for _ in mods):
        k += 1
    return k


def basis(i):
    return tuple(1 if j == i else 0 for j in range(len(MODS)))


# a homomorphism from P is fixed by the images of the three basis vectors, each of an order dividing its modulus
images = [[x for x in ELEMS if MODS[i] % order(x) == 0] for i in range(3)]
assert [len(c) for c in images] == [4, 9, 36]
endos = []
for u in product(*images):
    def s(x, u=u):
        out = tuple(0 for _ in MODS)
        for i, a in enumerate(x):
            out = add(out, mul(a, u[i]))
        return out
    endos.append(s)
assert len(endos) == 1296
p = (1, 1, 1)
assert order(p) == 6
fixing = [s for s in endos if s(p) == p]
assert len(fixing) == 36
E = [x for x in ELEMS if all(s(x) == x for s in fixing)]
assert sorted(E) == sorted(mul(k, p) for k in range(6))

# (Z/6, 1) is initial among the pairs (G, g) with G a product of at most two of Z/2, Z/3, Z/6
for shape in [()] + [(m,) for m in MODS] + list(product(MODS, repeat=2)):
    G = list(product(*(range(m) for m in shape)))
    for g in G:
        homs = 0
        for c in G:                                          # a homomorphism Z/6 → G is k ↦ k c, for c = f(1)
            f = [mul(k, c, shape) for k in range(6)]
            if mul(6, c, shape) != f[0] or any(f[(a + b) % 6] != add(f[a], f[b], shape)
                                               for a in range(6) for b in range(6)):
                continue
            homs += c == g
        assert homs == 1

ALT = ("Left: E with an arrow e to P, a loop s on P, arrows from P to w 1 and w k, and an arrow from w 1 to X. Right: "
       "Z/6 with an arrow to the product of Z/2, Z/3 and Z/6, a loop s with s(p) = p, and arrows from the product to "
       "the three factors.")


@figure("f6-aft-weakly-initial", size=(FULL, 2.0), panels=2, alt=ALT)
def weakly_initial(a, b):
    d = Diagram(a)
    d.obj("E", (0.0, 0.6))
    d.obj("P", (1.5, 0.6))
    d.obj("w1", (3.0, 1.3), "w_1")
    d.obj("wk", (3.0, -0.1), "w_k")
    d.obj("X", (4.4, 1.3))
    d.arr("E", "P", "e")
    d.loop("P", "s", angle=90.0)
    d.arr("P", "w1", r"\pi_1")
    d.arr("P", "wk", r"\pi_k", side="right")
    d.arr("w1", "X", "f")
    a.label((3.0, 0.65), r"\vdots", pos="center", size="small", color="muted")
    a.caption = "the proof"
    e = Diagram(b)
    e.obj("C", (0.0, 0.6), r"\mathbb{Z}/6")
    e.obj("P", (2.0, 0.6), r"P", color="accent")
    e.obj("f2", (3.8, 1.4), r"\mathbb{Z}/2")
    e.obj("f3", (3.8, 0.6), r"\mathbb{Z}/3")
    e.obj("f6", (3.8, -0.2), r"\mathbb{Z}/6")
    e.arr("C", "P", r"1 \mapsto p")
    e.loop("P", r"s(p) = p", angle=90.0)
    for k in ("f2", "f3", "f6"):
        e.arr("P", k, "", color="muted")
    b.label((2.0, -0.35), r"p = (1, 1, 1)", pos="center", size="footnotesize", color="accent")
    b.caption = "exponent dividing $6$"
