"""F6, Chapter 5, fig:lim-cone. A cone over a diagram of shape • → • ← • and its universal factorization.

The diagram is f: X → Z ← Y: g. A cone with apex T has three legs, to X, Y and Z, and the triangles commute; the leg
to Z is f ∘ t_X = g ∘ t_Y, drawn muted. The limit L is the cone through which every cone factors by exactly one map,
dashed. The program takes X = {0, 1, 2, 3}, Y = {0, 1, 2}, Z = {0, 1} with f and g the remainders mod 2, computes L
as the compatible families (x, y, z), and checks that every cone with an apex of at most two elements factors through
L by exactly one map. It also checks that L has 6 elements, as the fibre product of fig:lim-pullback.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X, Y, Z = range(4), range(3), range(2)
f = {x: x % 2 for x in X}
g = {y: y % 2 for y in Y}
L = [(x, y, z) for x in X for y in Y for z in Z if f[x] == z and g[y] == z]
assert len(L) == 6


def maps(A, B):
    return [dict(zip(A, v)) for v in product(B, repeat=len(A))]


cones = 0
for n in range(3):
    T = tuple(range(n))
    for tx in maps(T, X):
        for ty in maps(T, Y):
            for tz in maps(T, Z):
                if all(f[tx[t]] == tz[t] == g[ty[t]] for t in T):
                    cones += 1
                    assert sum(all(u[t] == (tx[t], ty[t], tz[t]) for t in T) for u in maps(T, L)) == 1
assert cones == 1 + 6 + 36

ALT = ("X at the left, Y at the right and Z below between them, with arrows f from X to Z and g from Y to Z. Above "
       "the middle, L with legs to X, Y and Z, and higher up T with legs to X and Y and a dashed arrow down to L.")


@figure("f6-lim-cone", size=(FULL, 2.2), alt=ALT)
def cone(c):
    d = Diagram(c)
    d.obj("X", (-1.8, 0.0))
    d.obj("Y", (1.8, 0.0))
    d.obj("Z", (0.0, -1.0))
    d.obj("L", (0.0, 0.7))
    d.obj("T", (0.0, 1.9))
    d.arr("X", "Z", "f", side="right")
    d.arr("Y", "Z", "g")
    d.arr("L", "X", r"p_X", side="right")
    d.arr("L", "Y", r"p_Y")
    d.arr("L", "Z", r"p_Z", color="muted", at=0.35)
    d.arr("T", "X", r"t_X", side="right", bend=-0.15)
    d.arr("T", "Y", r"t_Y", bend=0.15)
    d.arr("T", "L", "u", dash="dashed", color="accent")
