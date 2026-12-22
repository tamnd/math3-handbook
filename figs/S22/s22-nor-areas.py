"""S22, Chapter 4, fig:nor-areas (03-nor-areas.md).

(a) The area Phi(1) = 0.8413 to the left of z = 1. (b) The area 0.1587 to the left of -1 and the equal area to the right
of 1: Phi(-1) = 1 - Phi(1).
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import Phi, area_under, phi, scaled

SY = 10
f = scaled(phi, SY)

assert abs(Phi(1) - 0.8413) < 5e-5 and abs(Phi(-1) - 0.1587) < 5e-5
assert abs(Phi(-1) - (1 - Phi(1))) < 1e-12


@figure("s22-nor-areas", size=(FULL, 1.6), panels=2, aspect="auto", alt="Two copies of the standard normal curve. (a) The whole area to the left of z = 1 is shaded and marked 0.8413. (b) Only the two tails are shaded: the area to the left of -1 and the area to the right of 1, each marked 0.1587.")
def areas(a, b):
    for c in (a, b):
        c.axes(-3.6, 3.6, 0, SY * 0.45, xlabel="z", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=(),
               origin=(0, 0), zero="", halo=True)
    area_under(a, phi, -3.6, 1, sy=SY)
    a.function(f, -3.6, 3.6, color="accent")
    a.text((-0.3, 1.2), "0.8413")
    a.caption = r"$\Phi(1)$"
    area_under(b, phi, -3.6, -1, sy=SY)
    area_under(b, phi, 1, 3.6, sy=SY)
    b.function(f, -3.6, 3.6, color="accent")
    b.segment((-2.6, 0.56), (-1.7, 0.22), color="muted", width=0.4)
    b.segment((2.6, 0.56), (1.7, 0.22), color="muted", width=0.4)
    b.label((-2.8, 0.75), "0.1587", size="footnotesize")
    b.label((2.8, 0.75), "0.1587", size="footnotesize")
    b.caption = r"$\Phi(-1) = 1 - \Phi(1)$"
