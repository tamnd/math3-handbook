"""F8, Chapter 5, fig:acfm-test. The two fields M and N of the test for elimination, which share A, k and C.

The program checks the two cases on a small field. A nonzero polynomial of degree n has at most n roots, so in F_7 the
nontrivial equation x^3 - 2 = 0 has its solutions among few points, while the system with only the inequation
x (x^2 - 2) != 0 has at least 7 - 3 solutions: one more field element always avoids finitely many roots.
"""

from mhb.figlib import FULL, figure, tint

P = 7
EQ = [x for x in range(P) if (x ** 3 - 2) % P == 0]
NE = [x for x in range(P) if (x * (x * x - 2)) % P != 0]
assert len(EQ) <= 3 and len(NE) >= P - 3

M_BOX, N_BOX = (0.0, 0.0, 6.6, 3.6), (3.4, 0.0, 10.0, 3.6)
C_BOX, K_BOX, A_BOX = (3.7, 0.3, 6.3, 3.3), (4.05, 0.6, 5.95, 2.2), (4.4, 0.9, 5.6, 1.7)


def inside(p, box):
    return box[0] < p[0] < box[2] and box[1] < p[1] < box[3]


B_PT, M_PT, N_PT = (5.0, 2.75), (1.7, 1.8), (8.3, 1.8)
assert inside(B_PT, C_BOX) and not inside(B_PT, K_BOX)
assert inside(M_PT, M_BOX) and not inside(M_PT, N_BOX) and inside(N_PT, N_BOX) and not inside(N_PT, M_BOX)
for inner, outer in ((A_BOX, K_BOX), (K_BOX, C_BOX), (C_BOX, M_BOX), (C_BOX, N_BOX)):
    assert outer[0] < inner[0] and inner[2] < outer[2] and outer[1] < inner[1] and inner[3] < outer[3]

ALT = ("Two large overlapping boxes, M on the left and N on the right. In the overlap are three nested boxes: A inside k "
       "inside C. A filled point b lies in C outside k. One hollow point lies in M outside N, and another in N outside "
       "M: solutions of a system without equations.")


@figure("f8-acfm-test", size=(FULL * 0.95, 2.2), alt=ALT)
def test(c):
    c.rounded_rect(*M_BOX, 0.3, color="ink", width=0.8, fill=tint("accent", 0.95))
    c.rounded_rect(*N_BOX, 0.3, color="ink", width=0.8, fill=tint("accent", 0.95), opacity=0.6)
    c.rounded_rect(*C_BOX, 0.25, color="accent", width=0.9, fill=tint("accent", 0.84))
    c.rounded_rect(*K_BOX, 0.2, color="accent", width=0.7, fill=tint("accent", 0.74))
    c.rounded_rect(*A_BOX, 0.15, color="accent", width=0.7, fill=tint("accent", 0.62))
    c.label((0.25, 3.3), "M", pos="right")
    c.label((9.75, 3.3), "N", pos="left")
    c.label((3.85, 3.05), "C", pos="right", color="accent")
    c.label((4.15, 1.95), "k", pos="right", color="accent", size="small")
    c.label((5.0, 1.3), "A", pos="center", size="small")
    c.point(B_PT, "b", pos="right", r=2.6, color="accent")
    c.point(M_PT, r=2.4, hollow=True)
    c.point(N_PT, r=2.4, hollow=True)
    c.text((1.7, 1.45), "a solution", pos="below", size="footnotesize")
    c.text((8.3, 1.45), "another one", pos="below", size="footnotesize")
