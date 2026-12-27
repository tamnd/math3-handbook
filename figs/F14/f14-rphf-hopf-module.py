"""F14, Chapter 9, fig:rphf-hopf-module. The composite of the two maps between a Hopf module and its coinvariants.

The program checks the four pictures for the Hopf module M = H, with H Sweedler's algebra: they are equal, and the first
one is not equal to the picture without the antipode.
"""

from mhb.figlib import FULL, figure

from _hopf14 import comul, equal, mul, ring, sweedler
from _modules14 import act, coact
from _strings14 import box, strand

H = sweedler()
FIRST = [(0, "Delta"), (0, "Delta"), (1, "S"), (0, "mu"), (0, "mu")]
SECOND = [(0, "Delta"), (1, "Delta"), (1, "S"), (1, "mu"), (0, "mu")]
THIRD = [(0, "Delta"), (1, "eps")]
assert equal(H, 1, FIRST, SECOND, THIRD, []) and not equal(H, 1, [x for x in FIRST if x[1] != "S"], [])

ALT = ("Four pictures with equality signs between them, each with a straight strand M. In the first one two strands leave "
       "M to the right at two dots and come back to M at two dots lower down. The inner strand has a box S. In the "
       "second one a single strand leaves M, splits at a dot into two strands, the left one with a box S, which meet "
       "again at a dot, and comes back to M. In the third one the strand that leaves M ends in a small ring. The fourth "
       "one is the strand M.")
TOP = 3.6


@figure("f14-rphf-hopf-module", size=(FULL, 2.3), alt=ALT)
def hopf_module(a):
    def line(x):
        strand(a, [(x, TOP), (x, 0.0)])
        a.label((x, 0.0), "M", pos="below", size="small")

    line(0.5)
    coact(a, 0.5, 3.1, 2.1, 2.2)
    strand(a, [(2.1, 2.2), (2.1, 1.2)])
    act(a, 0.5, 0.4, 2.1, 1.2)
    coact(a, 0.5, 2.6, 1.2, 2.1)
    strand(a, [(1.2, 2.1), (1.2, 1.4)])
    act(a, 0.5, 0.95, 1.2, 1.4)
    box(a, (1.2, 1.75), "S", w=0.5)
    a.label((2.9, 1.8), "=", pos="center", size="small")

    line(3.7)
    coact(a, 3.7, 3.1, 4.9, 2.6)
    comul(a, 4.5, 5.3, 2.2, h=0.4)
    for z in (4.5, 5.3):
        strand(a, [(z, 2.2), (z, 1.3)])
    mul(a, 4.5, 5.3, 1.3, h=0.4)
    act(a, 3.7, 0.4, 4.9, 0.9)
    box(a, (4.5, 1.75), "S", w=0.5)
    a.label((6.2, 1.8), "=", pos="center", size="small")

    line(7.0)
    coact(a, 7.0, 3.1, 8.0, 2.4)
    strand(a, [(8.0, 2.4), (8.0, 1.9)])
    ring(a, (8.0, 1.9))
    a.label((8.9, 1.8), "=", pos="center", size="small")
    line(9.7)
