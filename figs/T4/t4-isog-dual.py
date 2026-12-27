"""T4, Chapter 9, fig:isog-dual.

The dual isogeny as a diagram, with the counts of the F_5 example of Section 9.3. phi : E -> E' is the 3-isogeny
of y^2 = x^3 + x + 1 over F_5 with kernel {O, (2, 1), (2, 4)}, onto E' : y^2 = x^3 + x + 4. Its dual
phihat : E' -> E has phihat phi = [3] on E and phi phihat = [3] on E'. Under each map the program records the order
of the kernel over the algebraic closure: 3 for phi and phihat, 9 for [3].

The method: the program checks that E(F_5) has 9 points, that (2, 1) and (2, 4) are its points of order 3, as the
affine points where psi_3 = 3x^4 + 6x^2 + 12x - 1 vanishes, and that Velu's formulas give a4' = 1 - 5v = 1 and
a6' = 1 - 7w = 4 modulo 5 with v = 2(3 * 4 + 1) and w = 4 f(2) + 2v.
"""

from mhb.figlib import figure

PR = 5
PTS = [(x, y) for x in range(PR) for y in range(PR) if (y * y - x ** 3 - x - 1) % PR == 0]
assert len(PTS) + 1 == 9
assert [P for P in PTS if (3 * P[0] ** 4 + 6 * P[0] ** 2 + 12 * P[0] - 1) % PR == 0] == [(2, 1), (2, 4)]
v = 2 * (3 * 4 + 1)
w = 4 * (8 + 2 + 1) + 2 * v
assert ((1 - 5 * v) % PR, (1 - 7 * w) % PR) == (1, 4)

ALT = ("Two boxes, E on the left and E' on the right. An arrow phi goes from E to E' along the top, and an arrow phi "
       "hat comes back along the bottom. A loop on E is labelled [3] = phi hat phi, and a loop on E' is labelled [3] "
       "= phi phi hat. The labels of phi and phi hat give the kernel order 3.")


@figure("t4-isog-dual", size=(4.2, 1.7), aspect="equal", alt=ALT)
def dual(c):
    c.view(-1.9, 5.9, -1.35, 1.35)
    c.rounded_rect(-0.5, -0.4, 0.5, 0.4, 0.12, color="series1", width=0.7)
    c.rounded_rect(3.5, -0.4, 4.5, 0.4, 0.12, color="series2", width=0.7)
    c.label((0, 0), "E", pos="center")
    c.label((4, 0), "E'", pos="center")
    c.path([(0.6, 0.25), (2.0, 0.75), (3.4, 0.25)], arrow="->", smooth=True, width=0.7)
    c.label((2.0, 0.78), r"\phi \ (\#\ker = 3)", pos="above", size="small")
    c.path([(3.4, -0.25), (2.0, -0.75), (0.6, -0.25)], arrow="->", smooth=True, width=0.7)
    c.label((2.0, -0.78), r"\hat{\phi} \ (\#\ker = 3)", pos="below", size="small")
    c.arc((-0.85, 0.0), 0.42, 40, 320, arrow="->", width=0.6)
    c.label((-1.3, 0.0), r"[3]", pos="left", size="small")
    c.label((-1.3, -0.45), r"= \hat{\phi}\phi", pos="left", size="scriptsize")
    c.arc((4.85, 0.0), 0.42, 220, 500, arrow="->", width=0.6)
    c.label((5.3, 0.0), r"[3]", pos="right", size="small")
    c.label((5.3, -0.45), r"= \phi\hat{\phi}", pos="right", size="scriptsize")
