"""S22, Chapter 4, fig:nor-standard (02-nor-standard.md).

The standard normal curve y = phi(z) for -4 <= z <= 4. Its top is (0, 0.3989); it falls to 0.2420 at z = 1, to 0.0540
at z = 2 and to 0.0044 at z = 3, and is the same at -z as at z.
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import phi, scaled, yaxis

SY = 10

assert abs(phi(0) - 0.3989) < 5e-5 and abs(phi(1) - 0.2420) < 5e-5
assert abs(phi(2) - 0.0540) < 5e-5 and abs(phi(3) - 0.0044) < 5e-5
for z in (0.3, 1.7, 2.9):
    assert phi(z) == phi(-z)


@figure("s22-nor-standard", size=(FULL, 2.0), aspect="auto", alt="A bell-shaped curve over the z-axis from -4 to 4. Its top is at z = 0 with the height 0.399. It falls on both sides in the same way, and beyond z = 3 and z = -3 it is almost on the axis. Dots mark the heights at z = -2, -1, 1 and 2.")
def standard(c):
    yt, yl = yaxis([0.1, 0.2, 0.3, 0.4], SY)
    c.axes(-4.2, 4.2, 0, SY * 0.45, xlabel="z", ylabel="y", xticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4],
           yticks=yt, yticklabels=yl, origin=(0, 0), zero="", halo=True)   # the curve top is at 0.4
    c.function(scaled(phi, SY), -4.2, 4.2, color="accent")
    c.point((0, SY * phi(0)), r"0.399", pos="above right")
    for z in (-2, -1, 1, 2):
        c.helper((z, 0), (z, SY * phi(z)))
        c.point((z, SY * phi(z)))
