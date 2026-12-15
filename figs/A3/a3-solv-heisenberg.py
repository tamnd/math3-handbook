"""A3, Chapter 10, fig:solv-heisenberg. The Heisenberg group mod 3 as stacks over a 3 x 3 grid.

The program writes an element of the Heisenberg group H_3 as a triple (a, b, c) for the unitriangular matrix
[[1, a, b], [0, 1, c], [0, 0, 1]] mod 3, with (a, b, c)(a', b', c') = (a + a', b + b' + a c', c + c'). It checks that
H_3 has 27 elements, that the center is the set of triples (0, b, 0) and has 3 elements, that every commutator lies
in the center, and that the quotient H_3 / Z is abelian. Each grid cell (a, c) holds the 3 elements over it, and the
cell (0, 0) holds the center.
"""

from mhb.figlib import FULL, figure

P = 3


def mul(x, y):
    a, b, c = x
    d, e, f = y
    return ((a + d) % P, (b + e + a * f) % P, (c + f) % P)


def inv(x):
    a, b, c = x
    return ((-a) % P, (a * c - b) % P, (-c) % P)


H = [(a, b, c) for a in range(P) for b in range(P) for c in range(P)]
E = (0, 0, 0)
assert all(mul(x, inv(x)) == E for x in H)
CENTER = {x for x in H if all(mul(x, y) == mul(y, x) for y in H)}
assert CENTER == {(0, b, 0) for b in range(P)}
COMMS = {mul(mul(x, y), mul(inv(x), inv(y))) for x in H for y in H}
assert COMMS == CENTER
assert len(H) == 27

ALT = ("A 3 by 3 grid of cells indexed by a and c from 0 to 2. Each cell holds a stack of 3 dots for b = 0, 1, 2, "
       "27 dots in all. The cell at a = 0, c = 0 is shaded: its 3 dots form the center Z, which is also the "
       "derived subgroup. Moving between cells is the abelian quotient H/Z, isomorphic to (Z/3)^2.")


@figure("a3-solv-heisenberg", size=(FULL, 3.2), alt=ALT)
def heis(c):
    w = 0.9
    for a in range(P):
        for cc in range(P):
            x0, y0 = a * w, cc * w
            if a == 0 and cc == 0:
                c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + w), (x0, y0 + w)], color="series2", k=0.55,
                         edge="ink", width=0.5)
            else:
                c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + w), (x0, y0 + w)], color="series1", k=0.9,
                         edge="ink", width=0.5)
            for b in range(P):
                c.point((x0 + w / 2, y0 + 0.2 + 0.25 * b), color="ink", r=1.3)
    for t in range(P):
        c.label((t * w + w / 2, 0), str(t), pos="below", size="footnotesize")
        c.label((0, t * w + w / 2), str(t), pos="left", size="footnotesize")
    c.label((1.5 * w, -0.35), "a", pos="below", size="footnotesize")
    c.label((-0.35, 1.5 * w), "c", pos="left", size="footnotesize")
    c.label((3 * w + 0.5, 2.2), r"27 \text{ elements } (a, b, c)", pos="right", size="footnotesize")
    c.label((3 * w + 0.5, 1.6), r"\text{stack} = \text{one coset of } Z", pos="right", size="footnotesize")
    c.label((3 * w + 0.5, 1.0), r"Z = H' = \{(0, b, 0)\}", pos="right", size="footnotesize", color="series2")
    c.label((3 * w + 0.5, 0.4), r"H/Z \cong (\mathbb{Z}/3)^2", pos="right", size="footnotesize",
            color="series1")
