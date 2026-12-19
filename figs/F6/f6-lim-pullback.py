"""F6, Chapter 5, fig:lim-pullback. The pullback square and the fibre product of two maps of sets.

Left: the pullback square of f: X → Z and g: Y → Z, with the corner mark at P = X ×_Z Y, and a commuting pair
a: T → X, b: T → Y that factors through P by exactly one map, dashed. Right: X = {0, 1, 2, 3}, Y = {0, 1, 2} and
Z = {0, 1} with f and g the remainders mod 2. The fibre product is the set of pairs (x, y) with f(x) = g(y), the six
accent dots of the grid X × Y. The program computes the fibre product, and checks its universal property against
all pairs of maps from sets T with at most two elements.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X, Y = range(4), range(3)
f = {x: x % 2 for x in X}
g = {y: y % 2 for y in Y}
P = [(x, y) for x in X for y in Y if f[x] == g[y]]
assert len(P) == 6


def maps(A, B):
    return [dict(zip(A, v)) for v in product(B, repeat=len(A))]


for n in range(3):
    T = tuple(range(n))
    for a in maps(T, X):
        for b in maps(T, Y):
            if all(f[a[t]] == g[b[t]] for t in T):
                assert sum(all(u[t] == (a[t], b[t]) for t in T) for u in maps(T, P)) == 1

ALT = ("Left: a square with P at the top left, Y at the top right, X at the bottom left and Z at the bottom right, "
       "with a corner mark at P; above it T with arrows to X and Y and a dashed arrow to P. Right: a grid of four "
       "columns 0 to 3 and three rows 0 to 2; the six dots where the column and the row have the same parity are in "
       "the accent colour.")


@figure("f6-lim-pullback", size=(FULL, 2.0), panels=2, alt=ALT)
def pullback(a, b):
    d = Diagram(a)
    d.obj("P", (0.0, 0.0), r"X \times_Z Y")
    d.half["P"] = (0.5, d.half["P"][1])
    d.obj("Y", (1.7, 0.0))
    d.obj("X", (0.0, -1.2))
    d.obj("Z", (1.7, -1.2))
    d.obj("T", (-1.3, 1.0))
    d.arr("P", "Y", "p_2")
    d.arr("P", "X", "p_1", side="right")
    d.arr("X", "Z", "f", side="right")
    d.arr("Y", "Z", "g")
    d.arr("T", "Y", "b", bend=0.2)
    d.arr("T", "X", "a", side="right", bend=-0.2)
    d.arr("T", "P", "", dash="dashed", color="accent")
    a.path([(0.25, -0.5), (0.45, -0.5), (0.45, -0.3)], color="ink")
    a.caption = "the pullback square"
    for x in X:
        b.label((0.5 * x, -0.4), str(x), pos="center", size="small")
    for y in Y:
        b.label((-0.4, 0.5 * y), str(y), pos="center", size="small")
    for x in X:
        for y in Y:
            on = (x, y) in P
            b.point((0.5 * x, 0.5 * y), color="accent" if on else "muted", r=2.4 if on else 1.4)
    b.label((0.75, -0.8), "X", pos="center", size="small")
    b.label((-0.8, 0.5), "Y", pos="center", size="small")
    b.caption = r"$X \times_Z Y$ inside $X \times Y$"
