"""S22, Chapter 2, fig:dst-unequal.

The ozone readings of 116 days in New York in 1973 (the data set airquality of R, Chambers et al. 1983), in the
unequal classes 0-20, 20-40, 40-60, 60-100 and 100-170 parts per billion, with the counts 33, 37, 15, 24 and 7.
(a) The counts drawn as heights: the wide classes look too big. (b) The same classes on a density scale, in percent
per ppb; the shaded part from 30 to 50 has the area 0.5 * 31.9 + 0.5 * 12.9 = 22.4 percent.
"""
from mhb.figlib import FULL, figure, tint

from s22_dst_draw import OZONE, bars, counts, density

E = [0, 20, 40, 60, 100, 170]
C = counts(OZONE, E)
assert C == [33, 37, 15, 24, 7]
H = density(OZONE, E)
assert [round(h, 2) for h in H] == [1.42, 1.59, 0.65, 0.52, 0.09]
SHADE = 0.5 * (37 + 15) / 116 * 100
assert round(SHADE, 1) == 22.4 and sum(1 for x in OZONE if 30 <= x < 50) == 26


@figure("s22-dst-unequal", size=(FULL, 2.0), panels=2, aspect="auto", alt="Two histograms of 116 ozone readings with the classes 0 to 20, 20 to 40, 40 to 60, 60 to 100 and 100 to 170. Left, the heights are the counts 33, 37, 15, 24 and 7, so the wide classes on the right look large. Right, the heights are densities in percent per ppb, 1.42, 1.59, 0.65, 0.52 and 0.09, and the part from 30 to 50 is shaded.")
def unequal(a, b):
    a.axes(0, 175, 0, 40, xlabel="", ylabel="", xticks=[0, 20, 40, 60, 100, 170], yticks=[10, 20, 30],
           zero="")
    bars(a, E, C)
    a.text((0, 42), "count", pos="above right", size="footnotesize")
    a.caption = "counts as heights"
    b.axes(0, 175, 0, 1.8, xlabel="", ylabel="", xticks=[0, 20, 40, 60, 100, 170],
           yticks=[0.5, 1.0, 1.5], zero="")
    bars(b, E, H)
    b.polygon([(30, 0), (40, 0), (40, H[1]), (30, H[1])], fill=tint("accent", 0.5), color="ink", width=0.5)
    b.polygon([(40, 0), (50, 0), (50, H[2]), (40, H[2])], fill=tint("accent", 0.5), color="ink", width=0.5)
    b.text((0, 1.9), r"\% per ppb", pos="above right", size="footnotesize")
    b.caption = "density scale"
