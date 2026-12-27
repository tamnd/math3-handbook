"""F6, Chapter 1, fig:cat-opening. Four universal properties of earlier volumes as one shape of arrows.

(a) The free group F(S) on a set S (A3): a function f from S to a group G extends to exactly one homomorphism from
F(S) to G. (b) The polynomial ring R[x] (A4): a ring homomorphism from R to S and an element s of S extend to
exactly one ring homomorphism from R[x] to S that sends x to s. (c) The product X × Y of spaces (G1): two maps
f and g from Z extend to exactly one map from Z to X × Y. (d) The least upper bound a ∨ b in a poset (F1): two
relations a ≤ c and b ≤ c give a ∨ b ≤ c. The dashed arrow is the one that the property gives.

The program checks each property on a small instance. (a) S = {a, b}, G = S_3, a ↦ (1 2) and b ↦ (1 2 3): the
extension of f to words respects products. (b) R = Z, S = Z/7 and s = 3: evaluation at 3 respects sums and
products. (c) f = cos and g = sin on [0, 2π]: the pair map followed by the projections gives f and g back. (d) The
divisors of 12 under divisibility, a = 4 and b = 6: the upper bounds of 4 and 6 are the multiples of 12.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

# (a) the free group on {a, b} into S_3
GEN = {"a": Perm((2, 1, 3)), "b": Perm((2, 3, 1))}


def ext(word):
    """The value of the extension of a ↦ (1 2), b ↦ (1 2 3) on a word; a capital letter is an inverse."""
    out = Perm.identity(3)
    for ch in word:
        p = GEN[ch.lower()]
        out = out * (p if ch.islower() else p.inv())
    return out


WORDS = ["", "a", "b", "A", "B", "ab", "ba", "aB", "bAb", "abAB"]
for u, v in product(WORDS, repeat=2):
    assert ext(u + v) == ext(u) * ext(v)
assert ext("aA") == ext("") and ext("ab") != ext("ba")     # S_3 is not abelian, so the order of letters counts

# (b) evaluation Z[x] -> Z/7 at x = 3, on polynomials of degree at most 2 with small coefficients
def ev(p):
    return sum(c * 3 ** i for i, c in enumerate(p)) % 7


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


POLYS = [list(c) for c in product(range(-2, 3), repeat=3)]
for p, q in product(POLYS[::7], POLYS[::11]):
    assert ev([a + b for a, b in zip(p, q)]) == (ev(p) + ev(q)) % 7
    assert ev(mul(p, q)) == ev(p) * ev(q) % 7
assert ev([0, 1]) == 3 and ev([1, 0, 1]) == 3                 # x goes to 3, and x^2 + 1 goes to 10 = 3 in Z/7

# (c) the pair map t -> (cos t, sin t) into R x R
for k in range(13):
    t = 2 * math.pi * k / 12
    pair = (math.cos(t), math.sin(t))
    assert pair[0] == math.cos(t) and pair[1] == math.sin(t)

# (d) the least upper bound of 4 and 6 among the divisors of 12
DIV = [d for d in range(1, 13) if 12 % d == 0]
upper = [c for c in DIV if c % 4 == 0 and c % 6 == 0]
assert upper == [12] and all(c % 12 == 0 for c in upper)

ALT = ("Four small diagrams side by side. (a) S goes into F of S, S goes into G by f, and a dashed arrow from F of S "
       "to G. (b) R goes into R of x, R goes into S by phi, and a dashed arrow from R of x to S sends x to s. (c) Z "
       "on top with arrows f and g down to X and Y, and a dashed arrow from Z to X times Y, which has the "
       "projections to X and Y. (d) a, a join b and b in a row at the bottom, with arrows from a and from b to a "
       "join b and up to c, and a dashed arrow up from a join b to c.")


@figure("f6-cat-opening", size=(FULL, 1.7), panels=4, ratios=(1, 1, 1.35, 1.3), alt=ALT)
def opening(pa, pb, pc, pd):
    a = Diagram(pa)
    a.obj("S", (0.0, 0.0))
    a.obj("F", (1.3, 0.0), "F(S)")
    a.obj("G", (1.3, -1.2), "G")
    a.arr("S", "F", r"\eta")
    a.arr("S", "G", "f", side="right")
    a.arr("F", "G", r"\bar f", side="left", dash="dashed", color="accent")
    pa.caption = "free group"
    b = Diagram(pb)
    b.obj("R", (0.0, 0.0))
    b.obj("Rx", (1.3, 0.0), "R[x]")
    b.obj("S", (1.3, -1.2), "S")
    b.arr("R", "Rx", "")
    b.arr("R", "S", r"\varphi", side="right")
    b.arr("Rx", "S", r"x \mapsto s", side="left", dash="dashed", color="accent")
    pb.caption = "polynomials"
    c = Diagram(pc)
    c.obj("Z", (0.0, 0.0))
    c.obj("P", (0.0, -1.2), r"X \times Y")
    c.half["P"] = (0.45, c.half["P"][1])       # the estimate counts \times as one character
    c.obj("X", (-1.4, -1.2), "X")
    c.obj("Y", (1.4, -1.2), "Y")
    c.arr("Z", "X", "f", side="right")
    c.arr("Z", "Y", "g", side="left")
    c.arr("Z", "P", "", dash="dashed", color="accent")
    c.arr("P", "X", "")
    c.arr("P", "Y", "")
    pc.caption = "product"
    d = Diagram(pd)
    d.obj("a", (-1.3, -1.2), "a")
    d.obj("b", (1.3, -1.2), "b")
    d.obj("j", (0.0, -1.2), r"a \vee b")
    d.half["j"] = (0.42, d.half["j"][1])       # the estimate counts \vee as one character
    d.obj("c", (0.0, 0.0), "c")
    d.arr("a", "j", "")
    d.arr("b", "j", "")
    d.arr("a", "c", r"\le", side="left")
    d.arr("b", "c", r"\le", side="right")
    d.arr("j", "c", "", dash="dashed", color="accent")
    pd.caption = "least upper bound"
