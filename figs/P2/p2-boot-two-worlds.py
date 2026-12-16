"""P2, Chapter 9, fig:boot-two-worlds (02-boot-idea.md). The real world and the bootstrap world.

A diagram with two rows. Top: the unknown law F gives the sample x_1, ..., x_n, and the statistic gives theta-hat.
Bottom: the empirical law F_n gives the bootstrap sample x*_1, ..., x*_n, and the same statistic gives theta-hat*.
A vertical arrow from the sample to F_n marks the one step that uses the data. No computation.
"""

from mhb.figlib import figure, style, tint

ALT = ("Two rows of three boxes joined by arrows. Top row: F, then the sample x 1 to x n, then theta hat equals T of "
       "F n. Bottom row: F n, then the bootstrap sample x star 1 to x star n, then theta hat star. An arrow goes "
       "down from the sample to F n. The top row is labelled the real world and the bottom row the bootstrap world.")

W, H = 1.7, 0.5


def box(c, p, text, accent=False):
    c.rounded_rect(p[0] - W / 2, p[1] - H / 2, p[0] + W / 2, p[1] + H / 2, 0.08,
                   color="accent" if accent else "ink", width=style.VECTOR,
                   fill=tint("accent", 0.85) if accent else "white")
    c.label(p, text, pos="center", size="footnotesize")


@figure("p2-boot-two-worlds", size=(4.8, 1.6), alt=ALT)
def worlds(c):
    xs, top, bot = (0.0, 2.6, 5.2), 1.2, 0.0
    box(c, (xs[0], top), r"F")
    box(c, (xs[1], top), r"x_1, \ldots, x_n")
    box(c, (xs[2], top), r"\hat\theta = T(F_n)")
    box(c, (xs[0], bot), r"F_n", True)
    box(c, (xs[1], bot), r"x^*_1, \ldots, x^*_n", True)
    box(c, (xs[2], bot), r"\hat\theta^* = T(F^*_n)", True)
    for y in (top, bot):
        for i in range(2):
            c.arrow((xs[i] + W / 2 + 0.05, y), (xs[i + 1] - W / 2 - 0.05, y), width=style.VECTOR)
    c.arrow((xs[1] - 0.2, top - H / 2 - 0.05), (xs[0] + W / 2 + 0.05, bot + 0.12), width=style.VECTOR, dash="dashed")
    c.text((xs[0] - W / 2, top + H / 2 + 0.05), "real world", pos="above right", size="scriptsize")
    c.text((xs[0] - W / 2, bot - H / 2 - 0.05), "bootstrap world", pos="below right", size="scriptsize")
