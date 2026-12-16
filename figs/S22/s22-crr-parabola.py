"""S22, Chapter 6, fig:crr-parabola (04-crr-limits.md).

The five points (x, x^2) for x = -2, ..., 2 lie on a parabola, but r = 0: the correlation sees no line.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import corr

XS = [-2, -1, 0, 1, 2]
YS = [x * x for x in XS]
assert abs(corr(XS, YS)) < 1e-12


@figure("s22-crr-parabola", size=(FULL * 0.45, 1.9), aspect="auto", alt="Five points on the parabola y = x squared, at x = -2, -1, 0, 1, 2, with the parabola drawn through them. The correlation is 0.")
def parabola(c):
    c.axes(-2.6, 2.6, 0, 4.6, xlabel="x", ylabel="y", xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4], origin=(0, 0))
    c.function(lambda x: x * x, -2.15, 2.15, color="muted")
    for x, y in zip(XS, YS):
        c.point((x, y))
    c.text((1.4, 4.6), "$r = 0$", size="footnotesize")
