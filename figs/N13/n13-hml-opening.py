"""N13, Chapter 6, fig:hml-opening. Three symbols of modulus at most 1.

Left: sgn. Middle: the real part cos(xi^2) of e^{i xi^2}, and the imaginary part dashed. Right: the indicator function
of the unit disc in the plane.
"""

import cmath
import math

from mhb.figlib import FULL, figure

END = 5.2


def chirp(x):
    return cmath.exp(1j * x * x)


for x in (0.3, 1.0, 4.4):
    assert abs(abs(chirp(x)) - 1) < 1e-12 and abs(chirp(x).real - math.cos(x * x)) < 1e-12

ALT = ("Three panels. Left: a step from -1 to 1 at 0. Middle: two waves around 0 that become faster and faster on both "
       "sides, with constant height 1. Right: a shaded unit disc in the plane.")


@figure("n13-hml-opening", size=(FULL * 0.95, 1.75), panels=3, share=False, aspect="auto", ratios=(1, 1.35, 1), alt=ALT)
def opening(s, e, d):
    s.axes(-2, 2, -1.25, 1.25, xlabel="", ylabel="", xticks=(), yticks=[1], over=0.15, zero="")
    s.label((0, -1), "-1", pos="right", size="footnotesize")
    s.segment((-2, -1), (0, -1), color="series1", width=1.2)
    s.segment((0, 1), (2, 1), color="series1", width=1.2)
    s.caption = r"$\operatorname{sgn} \xi$"
    e.axes(-END, END, -1.25, 1.25, xlabel="", ylabel="", xticks=(), yticks=(), over=0.3, zero="")
    e.function(lambda x: chirp(x).imag, -END, END, n=700, color="series2", width=0.8, dash="dashed")
    e.function(lambda x: chirp(x).real, -END, END, n=700, color="series1", width=1.1)
    e.caption = r"$e^{i\xi^2}$"
    ring = [(math.cos(2 * math.pi * k / 180), math.sin(2 * math.pi * k / 180)) for k in range(180)]
    d.region(ring, color="series1", k=0.7, edge="series1")
    d.axes(-1.12, 1.12, -1.25, 1.25, xlabel="", ylabel="", xticks=(), yticks=(), over=0.15, zero="")
    d.caption = r"$1_{\{|\xi| \le 1\}}$"
