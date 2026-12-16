"""S22, Chapter 5, fig:zsc-percents (03-zsc-percents.md).

An invented normal list of heights with mean 158 cm and SD 6 cm. The area between 152 and 167 cm, that is between
z = -1 and z = 1.5, is Phi(1.5) - Phi(-1) = 0.7745. The axis shows both scales.
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import Phi, area_under, phi, scaled

SY = 10
assert abs(Phi(1.5) - Phi(-1) - 0.7745) < 5e-5


@figure("s22-zsc-percents", size=(FULL, 2.1), aspect="auto", alt="A normal curve. The area between 152 and 167 cm is shaded and labelled 0.7745. Under the axis, the heights 146, 152, 158, 164 and 170 cm have the z-scores minus 2, minus 1, 0, 1 and 2, and 167 cm has the z-score 1.5.")
def percents(c):
    c.axes(-3.4, 3.4, 0, 4.2, xlabel="", ylabel="", xticks=[-2, -1, 0, 1, 1.5, 2],
           xticklabels=["146", "152", "158", "164", "167", "170"], yticks=(), origin=(-3.4, 0), zero="")
    area_under(c, phi, -1, 1.5, k=0.62, sy=SY)
    c.function(scaled(phi, SY), -3.4, 3.4, color="accent")
    for z, t in ((-2, "-2"), (-1, "-1"), (0, "0"), (1, "1"), (1.5, "1.5"), (2, "2")):
        c.label((z, -0.75), t, pos="below", size="footnotesize", gap=1)
    c.text((-3.4, -0.35), "cm", pos="left", size="footnotesize")
    c.text((-3.4, -1.0), "z", pos="left", size="footnotesize")
    c.text((0.2, 1.3), "0.7745", size="small")
