"""G25, Chapter 6, fig:ndpl-map. The classes of projective planes of Chapter 6.

Two overlapping boxes, the translation planes (with respect to some line) and the dual translation planes (with a
translation point). In their overlap: the Moufang planes, the Desarguesian planes and the Pappian planes, nested.
Outside both: the Hughes planes.
"""

from mhb.figlib import FULL, figure

ALT = ("A large box, projective planes. Inside it two overlapping boxes: on the left translation planes, with the Hall "
       "planes, and on the right dual translation planes, with the dual Hall planes. In the overlap three nested boxes: "
       "Moufang planes with the plane over the octonions, Desarguesian planes with the plane over the quaternions, and "
       "Pappian planes with the planes over fields. Outside the two boxes: the Hughes planes.")


@figure("g25-ndpl-map", size=(FULL * 0.8, 2.9), alt=ALT)
def plot(a):
    a.rounded_rect(0.0, 0.0, 12.0, 6.4, 0.3, color="ink", width=0.7)
    a.text((0.3, 6.0), "projective planes", pos="right", size="footnotesize")
    a.rounded_rect(0.6, 0.5, 8.0, 5.2, 0.3, color="series1", width=0.9)
    a.rounded_rect(4.0, 0.8, 11.4, 5.5, 0.3, color="series2", width=0.9)
    a.text((0.8, 4.85), "translation planes", pos="right", size="footnotesize", color="series1")
    a.text((11.2, 5.15), "dual translation planes", pos="left", size="footnotesize", color="series2")
    a.text((2.2, 2.6), "Hall planes", size="footnotesize")
    a.text((9.8, 2.6), "dual Hall planes", size="footnotesize")
    a.rounded_rect(4.3, 1.1, 7.7, 4.5, 0.25, color="series3", width=1.0)
    a.rounded_rect(4.6, 1.35, 7.4, 3.3, 0.2, color="series3", width=0.8)
    a.rounded_rect(4.9, 1.55, 7.1, 2.3, 0.15, color="series3", width=0.6)
    a.text((6.0, 4.15), "Moufang", size="footnotesize")
    a.label((6.0, 3.7), r"\Pi(\mathbb{O})", pos="center", size="footnotesize")
    a.text((6.0, 2.95), "Desarguesian", size="footnotesize")
    a.label((6.0, 2.55), r"\mathbf{P}^2(\mathbb{H})", pos="center", size="footnotesize")
    a.text((6.0, 1.95), "Pappian", size="footnotesize")
    a.text((11.7, 6.0), "Hughes planes", pos="left", size="footnotesize")
