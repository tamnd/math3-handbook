"""T3, Chapter 6, fig:anzr-repulsion. The square that thm:anzr-landau forbids for two real zeros.

The program checks for a grid of pairs that min(beta_1, beta_2) <= 1 - w is the complement of the open square."""

from mhb.figlib import FULL, figure

E = 3.0
for i in range(13):
    for j in range(13):
        x, y = i / 4, j / 4                      # 1 - beta_1 and 1 - beta_2 in units of w
        assert (min(1 - x, 1 - y) <= 1 - 1) == (not (x < 1 and y < 1))
ALT = ("A quarter plane. The axes show 1 - beta_1 and 1 - beta_2, with a tick at 1 on each. The square between 0 and 1 "
       "on both axes is shaded. The two strips next to the axes beyond the square and the rest of the plane are white.")


@figure("t3-anzr-repulsion", size=(FULL * 0.55, 2.5), aspect="equal", alt=ALT)
def repulsion(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], k=0.6)
    c.axes(0, E, 0, 2.6, xlabel=r"1 - \beta_1", ylabel=r"1 - \beta_2", xticks=[1], yticks=[1], over=0.15, zero="0")
    c.polyline([(1, 0), (1, 1), (0, 1)], color="accent", width=1.3)
    c.construction((1, 1), (E, 1), dash="dotted")
    c.construction((1, 1), (1, 2.6), dash="dotted")
