"""D15, Chapter 9, fig:mcmc-path. Step 1 of the proof of thm:mcmc-path-coupling: the glued coupling.

The lower row is a shortest path z_0, ..., z_r from x to y in H; the upper row is one step W_0, ..., W_r of the
glued coupling, with W_i of the law P(z_i, .). The program checks the arithmetic that the picture stands for: by
the triangle inequality and the bound 1 - alpha on each pair, E rho(W_0, W_r) <= r (1 - alpha) = (1 - alpha)
rho(x, y), for r = 1, ..., 50 and alpha in a grid of exact fractions.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

for r in range(1, 51):
    for k in range(1, 21):
        alpha = F(k, 20)
        pair = 1 - alpha
        assert sum(pair for _ in range(r)) == (1 - alpha) * r

XS = [0, 1, 2, 4, 5]
LOW = ["x = z_0", "z_1", "z_2", "z_{r-1}", "z_r = y"]
UP = ["W_0", "W_1", "W_2", "W_{r-1}", "W_r"]
assert len(XS) == len(LOW) == len(UP)

ALT = ("Two rows of five points. The lower row is a path x = z_0, z_1, z_2, dots, z_{r-1}, z_r = y, with solid "
       "lines between neighbouring points and three dots in the gap between z_2 and z_{r-1}. Above each z_i an "
       "arrow points up to the point W_i of the upper row, the state after one step. Neighbouring points of the "
       "upper row are joined by dotted lines, and the first of these carries, just below it, the label E rho at "
       "most 1 - alpha.")


@figure("d15-mcmc-path", size=(0.85 * FULL, 1.7), aspect="auto", alt=ALT)
def draw(c):
    lo, hi = 0.0, 1.0
    for i in range(len(XS) - 1):
        if XS[i + 1] - XS[i] == 1:
            c.segment((XS[i], lo), (XS[i + 1], lo), color="ink", width=style.CURVE)
            c.segment((XS[i], hi), (XS[i + 1], hi), color="series1", width=style.CTRL, dash="dotted")
    c.label((3.0, lo), r"\cdots", pos="center", size="footnotesize")
    c.label((3.0, hi), r"\cdots", pos="center", size="footnotesize")
    for x, a, b in zip(XS, LOW, UP):
        c.arrow((x, lo + 0.1), (x, hi - 0.1), color="muted", width=style.CTRL)
        c.point((x, lo), r=2.2)
        c.point((x, hi), r=2.2, color="series1")
        c.label((x, lo), a, pos="below", size="footnotesize", gap=4.0)
        c.label((x, hi), b, pos="above", size="footnotesize", gap=4.0, color="series1")
    c.label((0.5, hi), r"\mathbb{E}\,\rho \le 1 - \alpha", pos="below", size="footnotesize",
            color="series1", gap=3.0)
