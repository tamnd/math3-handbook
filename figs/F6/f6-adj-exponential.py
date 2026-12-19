"""F6, Chapter 6, fig:adj-exponential. A map X × Y → Z and its curried form, on finite sets.

Left: a map f: X × Y → Z factors as ev ∘ (f-hat × 1_Y), where ev: Z^Y × Y → Z evaluates and f-hat: X → Z^Y is the
curried form. The arrow f-hat × 1_Y is dashed. Right: X = {0, 1, 2}, Y = {0, 1} and Z = {0, 1}, with f(x, y) = 1 when
x + y is odd. The grid shows the values of f, and each column is the map f-hat(x): Y → Z. The program checks that
currying is a bijection from the 2^6 = 64 maps X × Y → Z to the (2^2)^3 = 64 maps X → Z^Y, that ev ∘ (f-hat × 1) = f
for each f, and the naturality in X: for u: X' → X, the curried form of f ∘ (u × 1) is f-hat ∘ u.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X, Y, Z = range(3), range(2), range(2)
pairs = [(x, y) for x in X for y in Y]
ZY = list(product(Z, repeat=len(Y)))            # a map Y → Z as the tuple of its values


def curry(f):
    return {x: tuple(f[(x, y)] for y in Y) for x in X}


seen = set()
for values in product(Z, repeat=len(pairs)):
    f = dict(zip(pairs, values))
    g = curry(f)
    assert all(g[x] in ZY for x in X)
    assert all(g[x][y] == f[(x, y)] for x, y in pairs)          # ev ∘ (f-hat × 1) = f
    seen.add(tuple(g[x] for x in X))
    for u in product(X, repeat=2):                               # u: X' = {0, 1} → X
        fu = {(xp, y): f[(u[xp], y)] for xp in range(2) for y in Y}
        assert {xp: tuple(fu[(xp, y)] for y in Y) for xp in range(2)} == {xp: g[u[xp]] for xp in range(2)}
assert len(seen) == 2 ** 6 == len(ZY) ** len(X)

f0 = {(x, y): (x + y) % 2 for x, y in pairs}
assert curry(f0) == {0: (0, 1), 1: (1, 0), 2: (0, 1)}

ALT = ("Left: X times Y with an arrow f to Z, Z to the Y times Y with an arrow ev to Z, and a dashed arrow f-hat times 1 "
       "from X times Y up to Z to the Y times Y. Right: a grid of six dots, three columns for x = 0, 1, 2 and two rows "
       "for y = 0, 1, with the dots where f is 1 filled; each column is boxed as one map from Y to Z.")


@figure("f6-adj-exponential", size=(FULL, 1.8), panels=2, alt=ALT)
def exponential(a, b):
    d = Diagram(a)
    d.obj("E", (0.0, 1.5), r"Z^Y \times Y")
    d.obj("Z", (2.4, 1.5), "Z")
    d.obj("P", (0.0, 0.0), r"X \times Y")
    d.arr("E", "Z", r"\mathrm{ev}")
    d.arr("P", "Z", "f", side="right")
    d.arr("P", "E", r"\hat f \times 1_Y", dash="dashed", color="accent")
    a.caption = "the universal property of ev"
    for x in X:
        b.rounded_rect(x - 0.28, -0.3, x + 0.28, 1.3, 0.1, color="muted")
        b.label((x, -0.55), rf"\hat f({x})", pos="center", size="footnotesize", color="accent")
        b.label((x, 1.6), rf"x = {x}", pos="center", size="footnotesize")
        for y in Y:
            p = (x, y)
            b.point(p, color="ink", hollow=f0[(x, y)] == 0, r=2.6)
    for y in Y:
        b.label((-0.7, y), rf"y = {y}", pos="center", size="footnotesize")
    b.caption = r"$f(x, y) = x + y \bmod 2$"
