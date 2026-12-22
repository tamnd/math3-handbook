"""G7, Chapter 12, fig:vspc-atlas. The three affine pages of P^2 and one point on all of them.

The page i has the coordinates x_j/x_i for j != i. The line x_j = 0 is an axis of the pages i != j. The program checks that
the transition maps of the text send the marked point from page to page.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

X = (F(4), F(6), F(5))
page = lambda i: tuple(X[j] / X[i] for j in range(3) if j != i)
(u, v), (u1, v1), (u2, v2) = page(0), page(1), page(2)
assert (1 / u, v / u) == (u1, v1) and (u1 / v1, 1 / v1) == (u2, v2) == (1 / v, u / v)

ALT = ("Three coordinate planes side by side, for the pieces x_0, x_1 and x_2 not 0. In the first one the axes are the lines "
       "x_2 = 0 and x_1 = 0, in the second one x_2 = 0 and x_0 = 0, and in the third one x_1 = 0 and x_0 = 0. Each line "
       "has the same colour in both of its planes. A point p is marked in each plane.")
NAMES = (("u", "v"), ("u'", "v'"), ("u''", "v''"))
COLOR = ("series1", "series2", "series3")
DASH = ("solid", "dashed", "dotted")
L = 2.0


@figure("g7-vspc-atlas", size=(FULL, 2.0), panels=3, alt=ALT)
def atlas(*cs):
    for i, c in enumerate(cs):
        j, k = [n for n in range(3) if n != i]
        c.polygon([(-L, -L), (L, -L), (L, L), (-L, L)], color="muted", width=0.4)
        for n, p, q, at, pos in ((k, (-L, 0), (L, 0), (-L / 2, 0), "below"), (j, (0, -L), (0, L), (0, -1.5), "right")):
            c.segment(p, q, color=COLOR[n], width=1.2, dash=DASH[n])
            c.label(at, f"x_{n} = 0", pos=pos, color=COLOR[n], size="footnotesize")
        c.label((L, 0), NAMES[i][0], pos="right", size="footnotesize")
        c.label((0, L), NAMES[i][1], pos="above", size="footnotesize")
        c.point(tuple(float(z) for z in page(i)), "p", pos="above right", color="ink", size="footnotesize")
        c.label((0, -L), rf"x_{i} \ne 0", pos="below", size="footnotesize")
