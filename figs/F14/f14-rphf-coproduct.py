"""F14, Chapter 9, fig:rphf-coproduct. The action on a tensor product of modules.

The program checks for the regular module of Sweedler's algebra that the picture is the action through the coproduct,
that it is an action, and that a group-like element acts by g (x) g.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _hopf14 import comul, run, sweedler
from _modules14 import act
from _strings14 import box, down, strand

H = sweedler()
ACTION = [(0, "Delta"), (1, "sigma"), (0, "mu"), (1, "mu")]           # A V W -> A A V W -> A V A W -> V A W -> V W
B = H.basis
twice = [(1, "Delta"), (2, "sigma"), (1, "mu"), (2, "mu")] + ACTION
once = [(0, "mu")] + ACTION
assert all(run(H, twice, w) == run(H, once, w) for w in product(B, repeat=4))          # a (b (v w)) = (ab) (v w)
g = (0, 1)
for v, w in product(B, repeat=2):
    gv, gw = H.mul(g, v), H.mul(g, w)
    assert run(H, ACTION, (g, v, w)) == {(p, q): s * t for p, s in gv.items() for q, t in gw.items()}

ALT = ("Two equations between pictures. In the first one a wide box a lies on two strands V and W. It is equal to a "
       "picture where the strand below a small box a splits into two. The left part ends on the strand V, and the right "
       "part crosses the strand V and ends on the strand W. In the second equation a wide box g on two strands V and W "
       "is equal to a box g on the strand V and a box g on the strand W.")
TOP = 3.0


@figure("f14-rphf-coproduct", size=(FULL, 1.95), alt=ALT)
def coproduct(a):
    def two(x, y=0.0):
        for z, n in ((x, "V"), (x + 0.9, "W")):
            strand(a, [(z, TOP), (z, 0.0)])
            a.label((z, 0.0), n, pos="below", size="small")

    two(0.6)
    box(a, (1.05, 1.5), "a", w=1.5)
    a.label((2.45, 1.5), "=", pos="center", size="small")
    two(4.5)
    strand(a, [(3.7, 2.7), (3.7, 2.2)])
    comul(a, 3.4, 4.0, 1.95, h=0.3)
    act(a, 4.5, 0.6, 3.4, 1.95)
    strand(a, down([(4.0, 1.95), (4.95, 1.05)]))
    act(a, 5.4, 0.6, 4.95, 1.05)
    box(a, (3.7, 2.7), "a")

    two(8.1)
    box(a, (8.55, 1.5), "g", w=1.5)
    a.label((9.95, 1.5), "=", pos="center", size="small")
    two(10.9)
    box(a, (10.9, 1.5), "g", w=0.5)
    box(a, (11.8, 1.5), "g", w=0.5)
