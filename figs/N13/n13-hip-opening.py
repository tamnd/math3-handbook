"""N13, Chapter 2, fig:hip-opening. The type diagram of the Fourier transform.

A bound ||f^||_q <= C ||f||_p is the point (1/p, 1/q) of the unit square. Known are (1, 0), L^1 to L^oo, and
(1/2, 1/2), L^2 to L^2. The theorem of Riesz and Thorin gives the segment between them. The program checks that the
midpoint of the segment is (3/4, 1/4), that is, p = 4/3 and q = 4.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

A, B = (Fr(1), Fr(0)), (Fr(1, 2), Fr(1, 2))
MID = tuple((a + b) / 2 for a, b in zip(A, B))
assert MID == (Fr(3, 4), Fr(1, 4)) and 1 / MID[0] == Fr(4, 3) and 1 / MID[1] == 4

ALT = ("The unit square with the axes 1/p and 1/q. A solid segment joins the point (1/2, 1/2), marked L^2 to L^2, and "
       "the point (1, 0), marked L^1 to L^infinity. Its midpoint (3/4, 1/4) is marked L^(4/3) to L^4.")


@figure("n13-hip-opening", size=(3.1, 2.7), aspect="equal", alt=ALT)
def opening(c):
    c.axes(0, 1, 0, 1, xlabel="", ylabel=r"\frac1q", xticks=[0.5, 0.75, 1],
           xticklabels=[r"\frac12", r"\frac34", "1"], yticks=[0.25, 0.5, 1],
           yticklabels=[r"\frac14", r"\frac12", "1"], over=0.15)
    c.label((1.15, 0), r"\frac1p", pos="below right", gap=2)
    c.path([(0, 1), (1, 1), (1, 0)], color="light", width=0.6)
    m = (float(MID[0]), float(MID[1]))
    c.path([(0, m[1]), m, (m[0], 0)], color="light", width=0.5, dash="dashed")
    c.segment((0.5, 0.5), (1, 0), color="accent", width=1.4)
    c.point((1, 0), label=r"L^1 \to L^\infty", pos="above right", size="scriptsize", gap=5)
    c.point((0.5, 0.5), label=r"L^2 \to L^2", pos="above", size="scriptsize")
    c.point(m, label=r"L^{4/3} \to L^4", pos="above right", size="scriptsize", color="accent")
