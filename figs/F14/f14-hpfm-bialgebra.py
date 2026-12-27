"""F14, Chapter 4, fig:hpfm-bialgebra. The four axioms of a bialgebra. The program checks them on Sweedler's algebra."""

from mhb.figlib import FULL, figure

from _hopf14 import comul, equal, mul, ring, run, sweedler
from _strings14 import down, frame, strand

H = sweedler()
assert equal(H, 2, [(0, "mu"), (0, "Delta")],
             [(1, "Delta"), (0, "Delta"), (1, "sigma"), (0, "mu"), (1, "mu")])
assert equal(H, 0, [(0, "eta"), (0, "Delta")], [(0, "eta"), (1, "eta")])
assert equal(H, 2, [(0, "mu"), (0, "eps")], [(0, "eps"), (0, "eps")])
assert run(H, [(0, "eta"), (0, "eps")], ()) == {(): 1}

ALT = ("Four equations between pictures. Left, the largest one: two strands meet at a dot and split again at a second "
       "dot, equal to two strands that both split, where the two strands in the middle cross and then meet the outer "
       "ones. Middle, top: a strand that begins at a ring and splits, equal to two strands that begin at rings. Middle, "
       "bottom: two strands that meet and end at a ring, equal to two strands that end at rings. Right: a strand with "
       "rings at both ends, equal to an empty frame.")

TOP = 2.8


@figure("f14-hpfm-bialgebra", size=(FULL, 1.75), alt=ALT)
def bialgebra(a):
    def equals(x, y):
        a.label((x, y), "=", pos="center", size="small")

    for x in (0.0, 0.9):
        strand(a, [(x, TOP), (x, 2.2)])
        strand(a, [(x, 0.0), (x, 0.6)])
    strand(a, [mul(a, 0.0, 0.9, 2.2), comul(a, 0.0, 0.9, 0.6)])
    equals(1.5, TOP / 2)
    u, v, w, z = 2.1, 2.9, 3.4, 4.2
    for x0, x1 in ((u, v), (w, z)):
        m = (x0 + x1) / 2
        strand(a, [(m, TOP), comul(a, x0, x1, 2.0)])
        strand(a, [(m, 0.0), mul(a, x0, x1, 0.8)])
    strand(a, [(u, 2.0), (u, 0.8)])
    strand(a, [(z, 2.0), (z, 0.8)])
    strand(a, down([(v, 2.0), (w, 0.8)]))
    strand(a, down([(w, 2.0), (v, 0.8)]))
    x = 5.5
    p = comul(a, x, x + 0.8, 1.9)
    strand(a, [(p[0], TOP), p])
    ring(a, (p[0], TOP))
    q = mul(a, x, x + 0.8, 0.9)
    strand(a, [q, (q[0], 0.0)])
    ring(a, (q[0], 0.0))
    for t in (x, x + 0.8):
        strand(a, [(t, 1.9), (t, 1.7)])
        strand(a, [(t, 0.9), (t, 1.1)])
    equals(x + 1.3, 2.25)
    equals(x + 1.3, 0.55)
    for t in (x + 1.8, x + 2.4):
        strand(a, [(t, 2.6), (t, 1.7)])
        ring(a, (t, 2.6))
        strand(a, [(t, 1.1), (t, 0.2)])
        ring(a, (t, 0.2))
    y = 9.0
    strand(a, [(y, 1.85), (y, 0.95)])
    ring(a, (y, 1.85))
    ring(a, (y, 0.95))
    equals(y + 0.45, TOP / 2)
    frame(a, y + 0.9, 0.95, y + 1.6, 1.85)
