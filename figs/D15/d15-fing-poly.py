"""D15, Chapter 4, fig:fing-poly. The fingerprints of a = 10110010 and b = 10100011 at all points modulo 11.

The program evaluates A(r) and B(r) mod 11 by Horner's rule for r = 0, ..., 10, checks the table of ex:fing-eleven,
and checks that the two values agree exactly at r = 1 and r = 10, the roots of z^4 - 1 modulo 11.
"""

from mhb.figlib import FULL, figure, style

P = 11
A_BITS, B_BITS = "10110010", "10100011"


def horner(bits, r):
    v = 0
    for ch in bits:
        v = (v * r + int(ch)) % P
    return v


A = [horner(A_BITS, r) for r in range(P)]
B = [horner(B_BITS, r) for r in range(P)]
assert A == [0, 4, 2, 6, 2, 7, 0, 4, 2, 8, 9]
assert B == [1, 4, 9, 3, 0, 10, 3, 2, 10, 4, 9]
AGREE = [r for r in range(P) if A[r] == B[r]]
assert AGREE == [1, 10] == [r for r in range(P) if (r**4 - 1) % P == 0]

ALT = ("A plot with r from 0 to 10 on the horizontal axis and the remainder from 0 to 10 on the vertical axis. "
       "Filled dots show A of r mod 11 and open dots show B of r mod 11, one of each for every r. At r = 1 the two "
       "dots coincide at height 4, and at r = 10 they coincide at height 9; these two places are circled. At all "
       "other r the filled and open dots are at different heights.")


@figure("d15-fing-poly", size=(FULL, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-0.6, 10.6, -0.8, 10.6, xlabel="r", ylabel="", xticks=list(range(0, 11)), yticks=[0, 2, 4, 6, 8, 10],
           over=0.3, origin=(-0.6, -0.8), zero="")
    for r in AGREE:
        c.point((r, A[r]), color="ink", hollow=True, r=5.0)
    for r in range(P):
        c.point((r, B[r]), color="series2", hollow=True, r=2.6)
        c.point((r, A[r]), color="series1", r=1.6)
