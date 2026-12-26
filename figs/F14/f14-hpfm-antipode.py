"""F14, Chapter 4, fig:hpfm-antipode. The axiom of the antipode. The program checks it on Sweedler's algebra."""

from mhb.figlib import FULL, figure

from _hopf14 import comul, equal, mul, ring, sweedler
from _strings14 import box, strand

H = sweedler()
assert equal(H, 1, [(0, "Delta"), (0, "S"), (0, "mu")], [(0, "eps"), (0, "eta")], [(0, "Delta"), (1, "S"), (0, "mu")])
assert not equal(H, 1, [(0, "S"), (0, "S")], [])

ALT = ("Three pictures with equality signs between them. In the first one a strand from above splits at a dot into two, "
       "the left strand passes a box S, and the two meet again at a dot. In the second one a strand from above ends at a "
       "ring, and below it a new strand begins at a ring. The third one is the first one with the box S on the right "
       "strand.")

TOP, W = 2.8, 1.1


@figure("f14-hpfm-antipode", size=(FULL, 1.75), alt=ALT)
def antipode(a):
    def loop(x, side):
        p, q = comul(a, x, x + W, 1.75), mul(a, x, x + W, 1.05)
        strand(a, [(p[0], TOP), p])
        strand(a, [q, (q[0], 0.0)])
        for t in (x, x + W):
            strand(a, [(t, 1.75), (t, 1.05)])
        box(a, (x + side * W, TOP / 2), "S")

    loop(0.0, 0)
    a.label((1.9, TOP / 2), "=", pos="center", size="small")
    for y0, y1 in ((TOP, 1.9), (0.9, 0.0)):
        strand(a, [(2.6, y0), (2.6, y1)])
    ring(a, (2.6, 1.9))
    ring(a, (2.6, 0.9))
    a.label((2.6, 1.9), r"\varepsilon", pos="right", size="small", gap=6.0)
    a.label((2.6, 0.9), r"\eta", pos="right", size="small", gap=6.0)
    a.label((3.3, TOP / 2), "=", pos="center", size="small")
    loop(4.1, 1)
