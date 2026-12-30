"""S13, Chapter 10, fig:fair-opening. (a) The products of two dice; the 27 even products are shaded. (b) The points
of Mai and Leo after 20 games, in which Mai scores with an even product and Leo with an odd product."""

from mhb.figlib import FULL, figure
from _s13 import histogram, plane
from _s13p import dice_grid

MAI, LEO = 16, 4


@figure("s13-fair-opening", size=(FULL, 2.4), alt="(a) A table with the first die from 1 to 6 down the left and the second die from 1 to 6 across the top. Each cell holds the product of the two dice. The 27 cells with an even product are shaded; the 9 cells with an odd product, where both dice are odd, are white. (b) A bar graph of the points after 20 games: Mai 16, Leo 4.")
def opening(c):
    n = dice_grid(c, lambda a, b: str(a * b), at=(0.0, 1.1), w=0.36, h=0.3, shade=lambda a, b: a * b % 2 == 0,
                  first=r"\times")
    assert n == 27 and 36 - n == 3 * 3
    c.text((1.26, -1.1), "(a) 27 even products of 36", pos="below", size="footnotesize")
    assert MAI + LEO == 20
    P = plane(c, 0, 3, 0, 20, ux=0.5, uy=0.09, ystep=4, yevery=1, names=(" ", "points"), grid=True,
              numbers=False, at=(3.4, -0.9))
    for k in range(4, 21, 4):
        c.label(P((0, k)), str(k), pos="left", size="scriptsize", gap=2)
    # two categories: a gap between the bars
    for x, name, v in ((1, r"\text{Mai}", MAI), (2, r"\text{Leo}", LEO)):
        histogram(c, P, [x - 0.35, x + 0.35], [v], k=0.7)
        c.label(P((x, 0)), name, pos="below", size="scriptsize", gap=2)
        c.label(P((x, v)), str(v), pos="above", size="scriptsize", gap=2)
    c.text(P((1.5, -4.2)), "(b) points after 20 games", pos="below", size="footnotesize")
