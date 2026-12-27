"""F8 Chapter 7, fig:mtyp-chain. The chain M_0, M_1, ... of length kappa^+ in the proof of the existence theorem.

The models are nested rounded boxes with a common lower left corner. The boxes drawn are M_0, M_1, M_2, M_omega,
M_alpha and M_(alpha+1), and the dashed box is the union. The program checks that each box lies inside the next, that
the small set A lies inside M_alpha and not inside M_2, and that the point b lies inside M_(alpha+1) and outside
M_alpha.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure, tint

NAMES = [r"\mathfrak{M}_0", r"\mathfrak{M}_1", r"\mathfrak{M}_2", r"\mathfrak{M}_\omega", r"\mathfrak{M}_\alpha",
         r"\mathfrak{M}_{\alpha + 1}"]
RIGHT = [1.3, 2.4, 3.4, 5.0, 7.1, 8.6]
TOP = [1.0, 1.3, 1.6, 2.0, 2.4, 2.75]
UNION = (10.3, 3.15)
A = (6.2, 1.15, 0.55, 0.38)  # center and half axes of the ellipse of A
B = (7.9, 1.2)


def inside(p, k):
    return 0 < p[0] < RIGHT[k] and 0 < p[1] < TOP[k]


assert all(a < b for a, b in zip(RIGHT, RIGHT[1:] + [UNION[0]])) and all(a < b for a, b in zip(TOP, TOP[1:]))
ELL = [(A[0] + A[2] * u, A[1] + A[3] * v) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))]
assert all(inside(p, 4) for p in ELL) and not all(inside(p, 2) for p in ELL)
assert inside(B, 5) and not inside(B, 4)

ALT = ("Six nested rounded boxes with a common lower left corner, labeled M_0, M_1, M_2, M_omega, M_alpha and "
       "M_alpha+1 at their upper right corners, inside a larger dashed box for the union. Dots before M_omega and "
       "after M_alpha+1 mark the steps that are left out. A small ellipse A lies in M_alpha, and an arrow from A goes to a point b "
       "in M_alpha+1 outside M_alpha: b realizes a type over A.")


@figure("f8-mtyp-chain", size=(FULL * 0.9, 2.3), alt=ALT)
def chain(c):
    c.rounded_rect(0, 0, UNION[0], UNION[1], 0.2, color="muted", width=0.7, dash="dashed")
    c.label((UNION[0] - 0.1, UNION[1] - 0.05), r"\mathfrak{M} = \bigcup_{\alpha < \kappa^+} \mathfrak{M}_\alpha",
            pos="below left", size="footnotesize", gap=3)
    for k in reversed(range(len(RIGHT))):
        fill = tint("accent", 0.95 - 0.04 * (len(RIGHT) - 1 - k))
        c.rounded_rect(0, 0, RIGHT[k], TOP[k], 0.15, fill=fill, color="ink", width=0.6)
        c.label((RIGHT[k] - 0.08, TOP[k] - 0.05), NAMES[k], pos="below left", size="footnotesize", gap=2)
    for x, y in ((4.2, 1.6), (9.4, 2.4)):
        c.label((x, y), r"\cdots", pos="center", size="footnotesize")
    pts = [(A[0] + A[2] * cos(2 * pi * t / 30), A[1] + A[3] * sin(2 * pi * t / 30)) for t in range(31)]
    c.polygon(pts, fill="white", color="accent", width=0.8)
    c.label((A[0], A[1]), "A", pos="center", size="footnotesize")
    c.arrow((A[0] + A[2] + 0.05, A[1]), (B[0] - 0.12, B[1]), color="accent", width=0.7)
    c.point(B, r=2.0, color="accent")
    c.label(B, "b", pos="above", size="footnotesize", gap=3)
