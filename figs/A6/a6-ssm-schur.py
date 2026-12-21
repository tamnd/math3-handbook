"""A6, Chapter 10, fig:ssm-schur. The two kinds of maps between simple modules.

Each module is an oval with four dots. On the left all dots of S go to the dot 0 of T. On the right the map is a
bijection. The program checks that the right map is a permutation and that the left map has one value.
"""

from mhb.figlib import FULL, figure

ZERO = [0, 0, 0, 0]
BIJ = [0, 2, 1, 3]
assert len(set(ZERO)) == 1 and sorted(BIJ) == list(range(4))

ALT = ("Two panels, each with an oval S on the left and an oval T on the right, each with four dots. In the left "
       "panel, arrows from all four dots of S meet at the dot 0 of T. In the right panel, the arrows join the dots "
       "of S to the dots of T one to one, in the accent colour.")

YS = [0.9, 0.3, -0.3, -0.9]


def oval(c, x, name):
    c.circle((x, 0), 1.0, color="muted", width=0.6)
    c.label((x, 1.0), name, pos="above", size="footnotesize")


def panel(c, x0, f, color):
    oval(c, x0, "S")
    oval(c, x0 + 3, "T")
    for i, y in enumerate(YS):
        c.point((x0, y), r=1.5)
        c.point((x0 + 3, YS[i]), r=1.5)
        c.arrow((x0 + 0.1, y), (x0 + 2.9, YS[f[i]]), color=color, width=0.6)


@figure("a6-ssm-schur", size=(FULL, 1.6), alt=ALT)
def schur(c):
    panel(c, 0.0, [3, 3, 3, 3], "muted")
    c.label((3.0, YS[3]), "0", pos="above right", size="footnotesize")
    c.label((1.5, -1.0), "f = 0", pos="below", size="footnotesize")
    panel(c, 6.0, BIJ, "accent")
    c.label((7.5, -1.0), r"f \text{ bijective}", pos="below", size="footnotesize", color="accent")
