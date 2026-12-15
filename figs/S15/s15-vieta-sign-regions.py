"""S15, Chapter 11, fig:vieta-sign-regions (04-vieta-signs.md).

The (S, P) plane split by the parabola P = S^2/4 and the S-axis: above the parabola no roots; between the parabola
and the S-axis two positive roots (S > 0) or two negative roots (S < 0); below the S-axis roots of opposite signs.
"""
import numpy as np

from mhb.figlib import WIDE, figure

par = lambda s: s * s / 4
L = 6.0


@figure("s15-vieta-sign-regions", size=(WIDE, 2.6), aspect="auto", alt="Axes S and P with the parabola P = S squared over 4. Three shaded regions: between the parabola and the positive half of the S-axis, between the parabola and the negative half, and the whole half-plane below the S-axis. The words no roots, two positive roots, two negative roots and opposite signs label the regions.")
def regions(c):
    c.axes(-L, L, -4, 9.5, xlabel="S", ylabel="P", xticks=[-4, -2, 2, 4], yticks=[2, 4, 6, 8], grid=False)
    sp = np.linspace(0, L, 60)
    c.region([(s, par(s)) for s in sp] + [(L, 0)], color="series1")
    c.region([(-s, par(s)) for s in sp] + [(-L, 0)], color="series2")
    c.region([(-L, 0), (L, 0), (L, -4), (-L, -4)], color="series3")
    c.function(par, -L, L, color="ink", ymax=9.5)
    c.text((-1.4, 6.0), "no roots", pos="center", size="footnotesize")
    c.text((4.3, 1.6), "two positive", pos="center", size="footnotesize")
    c.text((-4.3, 1.6), "two negative", pos="center", size="footnotesize")
    c.text((-3.0, -2.0), "opposite signs", pos="center", size="footnotesize")
    c.label((5.0, par(5.0)), "P = \\tfrac{S^2}{4}", pos="left", size="footnotesize")
