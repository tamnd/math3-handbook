"""F14, Chapter 4, fig:hpfm-frobenius. The Frobenius law.

The program checks the law on the 2 x 2 matrices, and that it fails for the coproduct of Sweedler's algebra.
"""

from mhb.figlib import FULL, figure

from _hopf14 import comul, equal, matrices, mul, sweedler
from _strings14 import strand

LAW = ([(1, "Delta"), (0, "mu")], [(0, "mu"), (0, "Delta")], [(0, "Delta"), (1, "mu")])
assert equal(matrices(2), 2, *LAW) and not equal(sweedler(), 2, *LAW)

ALT = ("Three pictures with equality signs between them, each with two strands a and b from above and two strands below. "
       "Left: the strand b splits, and its left part meets a. Middle: a and b meet at a dot, and the strand splits again "
       "at a second dot. Right: the strand a splits, and its right part meets b.")

TOP = 2.8


@figure("f14-hpfm-frobenius", size=(FULL, 1.95), alt=ALT)
def frobenius(a):
    def zigzag(x, d):
        """b splits and its inner part meets a, with a at the place x and b at x + 1.35 d."""
        inner, outer = x + 0.9 * d, x + 1.8 * d
        p = comul(a, inner, outer, 1.6)
        strand(a, [(p[0], TOP), p])
        strand(a, [(x, TOP), (x, 1.2)])
        strand(a, [(inner, 1.6), (inner, 1.2)])
        q = mul(a, x, inner, 1.2)
        strand(a, [q, (q[0], 0.0)])
        strand(a, [(outer, 1.6), (outer, 0.0)])

    def names(x0, x1, tex):
        a.label((x0, TOP), "a", pos="above", size="small")
        a.label((x1, TOP), "b", pos="above", size="small")
        a.label(((x0 + x1) / 2, -0.4), tex, pos="center", size="small")

    zigzag(0.0, 1)
    names(0.0, 1.35, r"a \Delta(b)")
    a.label((2.6, TOP / 2), "=", pos="center", size="small")
    for x in (3.4, 4.3):
        strand(a, [(x, TOP), (x, 2.2)])
        strand(a, [(x, 0.0), (x, 0.6)])
    strand(a, [mul(a, 3.4, 4.3, 2.2), comul(a, 3.4, 4.3, 0.6)])
    names(3.4, 4.3, r"\Delta(ab)")
    a.label((5.1, TOP / 2), "=", pos="center", size="small")
    zigzag(7.7, -1)
    names(6.35, 7.7, r"\Delta(a) b")
