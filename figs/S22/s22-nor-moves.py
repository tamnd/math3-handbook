"""S22, Chapter 4, fig:nor-moves (04-nor-any.md).

The standard normal curve (dashed), the normal curve with mean 3 and SD 1 (the same curve moved 3 to the right), and the
normal curve with mean 0 and SD 2 (twice as wide and half as high, top 0.1995).
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import normal, phi, scaled, yaxis

SY = 10

g, h = normal(3, 1), normal(0, 2)
assert abs(g(3) - phi(0)) < 1e-12 and abs(h(0) - phi(0) / 2) < 1e-12
assert abs(h(2) - phi(1) / 2) < 1e-12


@figure("s22-nor-moves", size=(FULL, 2.0), aspect="auto", alt="Three bell-shaped curves. A dashed curve with its top at 0 and the height 0.4. A solid curve of the same shape with its top at 3. A lower and wider solid curve with its top at 0 and the height 0.2.")
def moves(c):
    yt, yl = yaxis([0.1, 0.2, 0.3, 0.4], SY)
    c.axes(-6.2, 7.2, 0, SY * 0.45, xlabel="x", ylabel="y", xticks=[-6, -4, -2, 0, 2, 4, 6],
           yticks=yt, yticklabels=yl, origin=(0, 0), zero="", halo=True)   # the curves run through 0.2 and 0.4
    c.function(scaled(phi, SY), -6.2, 7.2, color="muted", dash="dashed")
    c.function(scaled(g, SY), -6.2, 7.2, color="accent")
    c.function(scaled(h, SY), -6.2, 7.2, color="accent")
    c.label((-0.75, SY * phi(-0.75)), r"\mu = 0,\ \sigma = 1", pos="left", size="footnotesize")
    c.label((4.0, SY * g(4.0)), r"\mu = 3,\ \sigma = 1", pos="above right", size="footnotesize")
    c.label((-4.0, SY * h(-4.0)), r"\mu = 0,\ \sigma = 2", pos="above left", size="footnotesize")
