"""S22, Chapter 5, fig:zsc-backwards (04-zsc-percentiles.md).

The table used backwards: the area 0.90 lies to the left of z = 1.28 (more exactly 1.2816), so 1.28 is the 90th
percentile of the standard normal curve.
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import Phi, area_under, phi, scaled
from s22_zsc_draw import zq

SY = 10
Z90 = zq(0.90)
assert abs(Z90 - 1.2816) < 5e-5 and abs(Phi(Z90) - 0.9) < 1e-9


@figure("s22-zsc-backwards", size=(FULL, 1.9), aspect="auto", alt="The standard normal curve. The area to the left of z = 1.28 is shaded and labelled 0.90; the small area to the right is labelled 0.10.")
def backwards(c):
    c.axes(-3.4, 3.4, 0, 4.2, xlabel="", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=(), origin=(-3.4, 0),
           zero="")
    area_under(c, phi, -3.4, Z90, k=0.62, sy=SY)
    c.function(scaled(phi, SY), -3.4, 3.4, color="accent")
    c.segment((Z90, 0), (Z90, SY * phi(Z90) + 0.9), color="ink", width=0.6)
    c.label((Z90, SY * phi(Z90) + 0.9), "z = 1.28", pos="above", size="footnotesize")
    c.text((-0.3, 1.3), "0.90", size="small")
    c.text((2.3, 0.9), "0.10", size="small")
    c.helper((2.0, 0.25), (2.2, 0.7))
