"""F14, Chapter 9, fig:rphf-coaction. The two laws of a comodule.

The program checks both laws for a comodule of dimension 2 over the 2 x 2 matrix coalgebra, with the coaction
e_j -> sum e_i (x) c_ij, and for the regular comodule of Sweedler's algebra.
"""

from mhb.figlib import FULL, figure

from _hopf14 import comul, equal, matrices, ring, sweedler
from _modules14 import coact
from _strings14 import strand

M = matrices(2)
for j in range(2):
    twice = {(i, k, l): 1 for l in range(2) for k in range(2) for i in range(2)}
    first = {(i, (i, k), (k, j)): 1 for k in range(2) for i in range(2)}               # rho on V in sum e_k (x) c_kj
    second = {(i,) + pair: v for i in range(2) for pair, v in M.co((i, j)).items()}    # Delta on C in sum e_i (x) c_ij
    assert first == second and {i: M.eps((i, j)) for i in range(2) if M.eps((i, j))} == {j: 1}
S = sweedler()
assert equal(S, 1, [(0, "Delta"), (0, "Delta")], [(0, "Delta"), (1, "Delta")]) and equal(S, 1, [(0, "Delta"), (1, "eps")], [])

ALT = ("Two equations between pictures. In the first one a straight strand V has two dots, and at each dot a strand C "
       "leaves it to the right and goes down, the upper one farther to the right. This is equal to a strand V with one "
       "dot, where a strand leaves to the right and splits at a second dot into two strands C. In the second equation "
       "the strand that leaves V ends in a small ring, and this is equal to the strand V.")
TOP = 3.0


@figure("f14-rphf-coaction", size=(FULL, 1.95), alt=ALT)
def coaction(a):
    def line(x, *names):
        strand(a, [(x, TOP), (x, 0.0)])
        a.label((x, 0.0), "V", pos="below", size="small")
        for z in names:
            a.label((z, 0.0), "C", pos="below", size="small")

    line(0.5, 1.4, 2.3)
    coact(a, 0.5, 2.4, 2.3, 1.2)
    coact(a, 0.5, 1.6, 1.4, 0.8)
    strand(a, [(2.3, 1.2), (2.3, 0.0)])
    strand(a, [(1.4, 0.8), (1.4, 0.0)])
    a.label((3.2, 1.5), "=", pos="center", size="small")
    line(4.1, 5.0, 5.9)
    coact(a, 4.1, 2.4, 5.45, 1.5)
    strand(a, [(5.45, 1.5), (5.45, 1.1)])
    comul(a, 5.0, 5.9, 0.7, h=0.4)
    strand(a, [(5.0, 0.7), (5.0, 0.0)])
    strand(a, [(5.9, 0.7), (5.9, 0.0)])

    line(8.3)
    coact(a, 8.3, 2.1, 9.3, 1.2)
    strand(a, [(9.3, 1.2), (9.3, 0.85)])
    ring(a, (9.3, 0.85))
    a.label((10.3, 1.5), "=", pos="center", size="small")
    line(11.2)
