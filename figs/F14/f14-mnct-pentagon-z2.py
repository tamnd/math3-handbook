"""F14, Chapter 1, fig:mnct-pentagon-z2. The pentagon for four vectors of degree 1 in Z/2.

The cocycle is ω(a, b, c) = (-1)^(abc). The program computes the value of ω on each edge from the degrees of the three
blocks that the edge moves, and checks that the two routes have the same product. It also checks that the constant
function -1 fails here.
"""

from math import prod

from mhb.figlib import FULL, figure

from _f14 import Diagram

omega = lambda a, b, c: (-1) ** (a * b * c)
deg = lambda t: t if isinstance(t, int) else (deg(t[0]) + deg(t[1])) % 2

P1 = (((1, 1), 1), 1)
P2, P3, P4 = ((1, (1, 1)), 1), (1, ((1, 1), 1)), (1, (1, (1, 1)))
P5 = ((1, 1), (1, 1))


def move(t):
    """The associator on t = ((x, y), z): the new brackets and the triple of the degrees."""
    (x, y), z = t
    return (x, (y, z)), (deg(x), deg(y), deg(z))


def edges():
    s, k1 = move(P1[0])
    assert (s, P1[1]) == P2
    t, k2 = move(P2)
    assert t == P3
    s, k3 = move(P3[1])
    assert (P3[0], s) == P4
    t, k4 = move(P1)
    assert t == P5
    t, k5 = move(P5)
    assert t == P4
    return k1, k2, k3, k4, k5


K = edges()
sign = [omega(*k) for k in K]
assert K == ((1, 1, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), (1, 1, 0))
assert sign == [-1, 1, -1, 1, 1] and prod(sign[:3]) == prod(sign[3:]) == 1
assert (-1) ** 3 != (-1) ** 2                          # the constant -1 does not satisfy the pentagon

ALT = ("A pentagon whose corners show the product of four factors of degree 1 with five kinds of brackets. The route on "
       "top has the edges omega(0, 1, 1) = 1 and omega(1, 1, 0) = 1. The route at the bottom has the edges "
       "omega(1, 1, 1) = -1, omega(1, 0, 1) = 1 and omega(1, 1, 1) = -1.")


def tex(t):
    return "1" if isinstance(t, int) else r"\,".join(tex(s) if isinstance(s, int) else f"({tex(s)})" for s in t)


def name(i):
    a, b, c = K[i]
    return rf"\omega({a}, {b}, {c}) = {sign[i]}"


@figure("f14-mnct-pentagon-z2", size=(FULL, 2.3), alt=ALT)
def pentagon(a):
    d = Diagram(a, size="small", label_size="footnotesize")
    for k, p, t in (("1", (0.0, 1.5), P1), ("5", (4.2, 2.8), P5), ("4", (8.4, 1.5), P4), ("2", (1.7, 0.0), P2),
                    ("3", (6.7, 0.0), P3)):
        d.obj(k, p, tex(t))
        d.half[k] = (0.68, 0.17)
    colour = lambda i: "accent" if sign[i] == -1 else "ink"
    d.arr("1", "5", name(3), offset=0.14)
    d.arr("5", "4", name(4), offset=0.14)
    d.arr("1", "2", name(0), side="right", color=colour(0))
    d.arr("2", "3", name(1), side="right", color=colour(1))
    d.arr("3", "4", name(2), side="right", color=colour(2))
