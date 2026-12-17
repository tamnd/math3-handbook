"""P3, Chapter 1, fig:pspace-doob-dynkin. A σ(X)-measurable Y factors through the values of X.

Ω is split into the three cells {X = -1}, {X = 0}, {X = 1} of fig:pspace-partition. A variable Y that is
σ(X)-measurable is constant on each cell, so Y = g(X) with g(-1) = g(1) = 1 and g(0) = 0 here (Y = |X|). The
program checks that the composition sends each cell to the value of Y on it.
"""

from mhb.figlib import FULL, figure, tint

X_OF = {"A-": -1, "A0": 0, "A+": 1}
G = {-1: 1, 0: 0, 1: 1}
Y_OF = {"A-": 1, "A0": 0, "A+": 1}
assert all(G[X_OF[k]] == Y_OF[k] for k in X_OF)

ALT = ("On the left a rectangle labelled Omega, cut into three horizontal strips: X = 1 at the top, X = 0 in the "
       "middle in the accent, and X = -1 at the bottom. Arrows labelled X go from the strips to the points 1, 0 and "
       "-1 on a vertical line in the middle. Arrows labelled g go from those points to the points 1 and 0 on a "
       "vertical line on the right: 1 and -1 both go to 1, and 0 goes to 0. A long arrow below, labelled Y, goes "
       "from the rectangle to the right line.")

Y_POS = {1: 2.5, 0: 1.5, -1: 0.5}       # the heights of the strips and of the values of X
V_POS = {1: 2.0, 0: 1.0}                # the heights of the values of Y


@figure("p3-pspace-doob-dynkin", size=(FULL, 2.0), aspect="auto", alt=ALT)
def factor(c):
    for v, y in Y_POS.items():
        fill = tint("accent", 0.7) if v == 0 else tint("muted", 0.85)
        c.polygon([(0, y - 0.5), (2.2, y - 0.5), (2.2, y + 0.5), (0, y + 0.5)], fill=fill, color="ink", width=0.4)
        c.text((1.1, y), f"$X = {v}$", size="footnotesize")
        c.point((5, y))
        c.label((5, y), str(v), pos="above left", size="footnotesize", gap=2)
        c.arrow((2.3, y), (4.85, y), width=0.5)
        c.arrow((5.15, y), (7.85, V_POS[G[v]]), width=0.5)
    c.text((1.1, 3.3), r"$\Omega$")
    c.text((3.55, 3.1), "$X$", size="footnotesize")
    c.text((6.5, 3.1), "$g$", size="footnotesize")
    c.segment((5, 0), (5, 3), color="muted", width=0.5)
    c.segment((8, 0), (8, 3), color="muted", width=0.5)
    for v, y in V_POS.items():
        c.point((8, y), color="accent")
        c.label((8, y), str(v), pos="right", size="footnotesize", gap=4)
    c.text((5, -0.3), r"values of $X$", size="footnotesize")
    c.text((8, -0.3), r"values of $Y$", size="footnotesize")
    c.path([(1.1, -0.1), (1.1, -0.75), (8, -0.75), (8, -0.45)], arrow="->", width=0.5)
    c.text((4.5, -0.95), r"$Y = g(X)$", size="footnotesize")
