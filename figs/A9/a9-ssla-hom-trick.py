"""A9, Chapter 5, fig:ssla-hom-trick. The module of maps in the proof of Weyl's theorem, and the projection it gives.

A diagram with no computed numbers. The heights a = 0 and a = 1 on the left are the numbers by which a map acts on W.
"""

from mhb.figlib import FULL, figure, tint

ALT = ("On the left two horizontal levels inside a frame named script V. The lower level, a = 0, is a thick colored "
       "line named script W. The upper level is a = 1. An oblique line C psi through 0 meets the upper level at the "
       "point psi. An arrow leads to the right picture: a box V split into W and ker psi, with psi equal to the "
       "identity on W and 0 on ker psi.")


@figure("a9-ssla-hom-trick", size=(FULL, 1.95), alt=ALT)
def hom_trick(c):
    c.rounded_rect(0, -0.35, 2.3, 1.3, 0.06, color="muted", width=0.6)
    c.label((0.08, 1.15), r"\mathcal{V}", pos="right", size="footnotesize")
    c.segment((0.15, 0), (2.15, 0), color="accent", width=1.6)
    c.label((0.2, -0.02), r"\mathcal{W},\ a = 0", pos="below right", size="footnotesize", color="accent")
    c.segment((0.15, 0.7), (2.15, 0.7), color="muted", width=0.7, dash="dashed")
    c.label((0.2, 0.72), "a = 1", pos="above right", size="footnotesize")
    c.segment((1.13, -0.25), (1.75, 1.15), color="ink", width=1.0)
    c.label((1.76, 1.12), r"\mathbb{C}\psi", pos="right", size="footnotesize")
    c.point((1.551, 0.7), color="ink")
    c.label((1.56, 0.68), r"\psi", pos="below right", size="footnotesize")
    c.point((1.241, 0), color="ink")
    c.label((1.25, -0.02), "0", pos="below right", size="footnotesize")
    c.arrow((2.42, 0.45), (2.88, 0.45), color="ink", width=0.8)
    c.label((3.9, 1.12), "V", pos="above", size="footnotesize")
    c.rounded_rect(3.0, -0.15, 3.85, 1.1, 0.05, fill=tint("accent", 0.8), color="accent", width=0.7)
    c.rounded_rect(3.95, -0.15, 4.8, 1.1, 0.05, color="ink", width=0.7)
    c.label((3.425, 0.72), "W", pos="center", size="footnotesize")
    c.label((3.425, 0.28), r"\psi = \operatorname{id}", pos="center", size="footnotesize")
    c.label((4.375, 0.72), r"\ker \psi", pos="center", size="footnotesize")
    c.label((4.375, 0.28), r"\psi = 0", pos="center", size="footnotesize")
