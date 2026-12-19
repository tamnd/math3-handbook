"""A6, Chapter 7, fig:injf-zorn. The chain of partial extensions in the proof of Baer's criterion.

Nested regions A in C_1 in C_2 in C inside B: the partial extensions (C_k, h_k) of f grow, and the union of a chain of
them is again one. At a maximal (C, h), an element b of B outside C gives the ideal I = {r : rb in C}, and h extends
to C + Rb by h(c + rb) = h(c) + re. The program checks this step on a case over Z: C = 4Z in B = Z, E = Q, h(4) = 1,
b = 1. Then I = 4Z, e = 1/4 has h(rb) = re for r in I, and the extension h(x) = x/4 is well defined and additive.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def h(c):
    assert c % 4 == 0
    return Fr(c, 4)


I = [r for r in range(-40, 41) if r % 4 == 0]                 # I = {r : r * 1 in 4Z}
e = Fr(1, 4)
assert all(h(r) == r * e for r in I)                           # h(rb) = re on I
assert all(h(c) + r * e == Fr(c + r, 4) for c in range(-12, 13, 4) for r in range(-5, 6))

ALT = ("Nested rounded regions inside a large region B. The innermost is A, then C 1, then C 2, then C, drawn in "
       "the accent colour as the maximal partial extension. A point b lies in B outside C, and a dashed curve "
       "around C and b is marked C plus R b. To the right, an arrow h goes from C plus R b to E. Under the picture: h of "
       "c plus r b equals h of c plus r e.")


@figure("a6-injf-zorn", size=(FULL, 2.4), alt=ALT)
def zorn(c):
    c.rounded_rect(0.0, 0.0, 6.4, 3.0, 0.3, color="ink", width=0.8)
    c.label((6.2, 2.75), "B", pos="center")
    c.rounded_rect(0.3, 0.3, 1.5, 1.5, 0.2, color="ink", width=0.7)
    c.label((0.9, 0.9), "A", pos="center")
    c.rounded_rect(0.2, 0.2, 2.4, 1.9, 0.25, color="muted", width=0.7)
    c.label((2.05, 1.65), "C_1", pos="center", size="footnotesize", color="muted")
    c.rounded_rect(0.12, 0.12, 3.2, 2.3, 0.3, color="muted", width=0.7)
    c.label((2.85, 2.05), "C_2", pos="center", size="footnotesize", color="muted")
    c.rounded_rect(0.05, 0.05, 4.0, 2.7, 0.35, color="accent", width=1.0)
    c.label((3.7, 2.45), "C", pos="center", color="accent")
    c.point((4.9, 1.3), color="accent", r=2.0)
    c.label((4.9, 1.3), "b", pos="right", color="accent")
    c.path([(4.0, 2.85), (5.4, 2.4), (5.6, 1.3), (5.3, 0.3), (4.0, -0.05)], color="accent", width=0.8,
           dash="dashed", smooth=True)
    c.label((5.75, 0.55), "C + Rb", pos="right", size="footnotesize", color="accent")
    c.label((8.0, 1.3), "E", pos="center")
    c.arrow((5.9, 1.3), (7.75, 1.3), width=0.8, label="h", pos="above", at=0.5)
    c.label((3.2, -0.55), "h(c + rb) = h(c) + re", pos="center", size="footnotesize")
