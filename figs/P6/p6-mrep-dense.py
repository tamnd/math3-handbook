"""P6, Chapter 8, fig:mrep-dense. The plan of the proof of thm:mrep-ito.

(a) The space L^2(F_T), the closed subspace R of the variables c + int_0^T H dB, drawn as a plane, the exponentials
E(int f dB)_T of step functions f as dots in it, and a variable Z orthogonal to all of them. (b) The steps of the
proof: the exponentials lie in R by Ito's formula, R is closed by the isometry, a Z orthogonal to the exponentials has
E[Z e^{lambda . Y}] = 0 for the increments Y, and so Z = 0.
"""

from mhb.figlib import FULL, figure

from _mrep import box

PLANE = [(0, 0), (3.2, 0), (4.2, 1.3), (1.0, 1.3)]
DOTS = [(0.8, 0.3), (1.5, 0.9), (2.2, 0.25), (2.9, 1.0), (3.4, 0.45), (1.9, 1.1), (1.2, 0.55)]
FOOT, TOP = (2.6, 0.65), (2.6, 2.35)
STEPS = [["$\\mathcal{E}(\\int f\\,dB)_T$ lies in $R$", "(Itô's formula)"],
         ["$R$ is closed", "(the isometry)"],
         ["$Z \\perp$ exponentials gives", "$E[Z e^{\\lambda \\cdot Y}] = 0$"],
         ["so $Z = 0$ and", "$R = L^2(\\mathcal{F}_T)$"]]

assert all(0 < x < 4.2 and 0 < y < 1.3 for x, y in DOTS) and FOOT[0] == TOP[0] and TOP[1] > 1.3

ALT = ("Two panels. The first one shows a tilted plane, labelled R, inside a larger space labelled L squared of F "
       "sub T. Seven dots on the plane stand for the exponentials of step functions. An arrow Z rises from the plane "
       "with a right angle mark at its foot. The second one shows four boxes joined by downward arrows: the "
       "exponentials lie in R by Itô's formula; R is closed by the isometry; a Z orthogonal to the exponentials has "
       "E of Z times e to the lambda dot Y equal to 0; so Z is 0 and R is all of L squared.")


@figure("p6-mrep-dense", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(1, 1), alt=ALT)
def dense(a, b):
    a.rounded_rect(-0.5, -0.5, 4.7, 2.7, 0.2, color="muted", width=0.4)
    a.label((4.6, 2.6), "L^2(\\mathcal{F}_T)", pos="below left", color="muted")
    a.region(PLANE, color="accent", k=0.85, edge="accent")
    a.label((3.9, 0.15), "R", color="accent")
    for p in DOTS:
        a.point(p, r=1.4)
    a.arrow(FOOT, TOP, width=0.8, label="Z", pos="right")
    a.right_angle(FOOT, (3.4, 0.65), (2.6, 1.4))
    a.text((1.25, 2.05), "exponentials", size="footnotesize")
    a.arrow((1.25, 1.85), (1.5, 1.0), color="muted", width=0.4)
    for i, lines in enumerate(STEPS):
        y = 3.3 - 1.1 * i
        box(b, 2, y, 3.6, 0.8, lines, color="accent" if i == 3 else "ink", width=0.9 if i == 3 else 0.6)
        if i < 3:
            b.arrow((2, y - 0.4), (2, y - 0.7), width=0.6)
