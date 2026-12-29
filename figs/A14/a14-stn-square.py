"""A14, Chapter 3, fig:stn-square. The square of Stone duality for a continuous map f from X to Y: f on top, the
maps epsilon_X and epsilon_Y down the sides, and the dual map of f^{-1} at the bottom. Checked by eye: the arrows go
X to Y, X down to S(Clop X), Y down to S(Clop Y), and S(Clop X) to S(Clop Y)."""

from mhb.figlib import figure

ALT = ("A square of four objects. Top left X, top right Y, with an arrow f from X to Y. Bottom left S of Clop X, "
       "bottom right S of Clop Y, with an arrow labelled the dual map of f inverse. Two vertical arrows go down, "
       "epsilon X on the left and epsilon Y on the right.")


@figure("a14-stn-square", size=(3.0, 1.7), alt=ALT)
def square(c):
    c.label((0, 1.6), "X", pos="center", size="small")
    c.label((3.4, 1.6), "Y", pos="center", size="small")
    c.label((0, 0), r"S(\operatorname{Clop} X)", pos="center", size="small")
    c.label((3.4, 0), r"S(\operatorname{Clop} Y)", pos="center", size="small")
    c.arrow((0.35, 1.6), (3.05, 1.6), width=0.5, label="f", pos="above", at=0.5)
    c.arrow((0.85, 0), (2.55, 0), width=0.5, label="(f^{-1})^*", pos="below", at=0.5)
    c.arrow((0, 1.3), (0, 0.3), width=0.5, label=r"\varepsilon_X", pos="left", at=0.5)
    c.arrow((3.4, 1.3), (3.4, 0.3), width=0.5, label=r"\varepsilon_Y", pos="right", at=0.5)
